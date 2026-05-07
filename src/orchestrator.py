"""Orchestrator - ควบคุมลำดับการสนทนาระหว่าง AI 2 ตัว"""

import uuid
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from .ai_client import AIClient
from .models import Message, Role, DebateSession

console = Console()


class DebateOrchestrator:
    """ตัวควบคุมหลักสำหรับการถกเถียง"""

    def __init__(
        self,
        client_a: AIClient,
        client_b: AIClient,
        persona_a: str,
        persona_b: str,
        summarizer_client: AIClient = None,
    ):
        self.client_a = client_a
        self.client_b = client_b
        self.persona_a = persona_a
        self.persona_b = persona_b
        self.summarizer = summarizer_client

    def run_debate(
        self,
        topic: str,
        max_rounds: int = 5,
    ) -> DebateSession:
        """
        เริ่มการถกเถียง

        Args:
            topic: หัวข้อสนทนา
            max_rounds: จำนวนรอบ (แต่ละรอบทั้ง 2 ฝ่ายพูด)

        Returns:
            DebateSession พร้อมข้อมูลทั้งหมด
        """
        session_id = str(uuid.uuid4())[:8]
        session = DebateSession(
            session_id=session_id,
            topic=topic,
            model_a_name=self.client_a.display_name,
            model_b_name=self.client_b.display_name,
            model_a_config={
                "model": self.client_a.model_name,
                "endpoint": self.client_a.endpoint,
                "temperature": self.client_a.temperature,
            },
            model_b_config={
                "model": self.client_b.model_name,
                "endpoint": self.client_b.endpoint,
                "temperature": self.client_b.temperature,
            },
        )

        # -------- Header --------
        console.print()
        console.print(Panel(
            f"[bold yellow]🎯 หัวข้อ: {topic}[/bold yellow]\n"
            f"[cyan]{self.client_a.display_name}[/cyan] vs "
            f"[magenta]{self.client_b.display_name}[/magenta]\n"
            f"จำนวนรอบ: {max_rounds}",
            title="🏟️ AI Debate Arena",
            border_style="bright_blue",
        ))

        # -------- System prompts --------
        system_a = self._build_system_prompt(
            self.persona_a, topic, self.client_a.display_name,
            self.client_b.display_name
        )
        system_b = self._build_system_prompt(
            self.persona_b, topic, self.client_b.display_name,
            self.client_a.display_name
        )

        # -------- Debate Loop --------
        for round_num in range(1, max_rounds + 1):
            console.print(f"\n{'='*60}")
            console.print(
                f"[bold]📢 รอบที่ {round_num}/{max_rounds}[/bold]"
            )
            console.print(f"{'='*60}")

            # --- Model A พูด ---
            self._do_turn(
                session=session,
                client=self.client_a,
                system_prompt=system_a,
                role=Role.MODEL_A,
                round_num=round_num,
                is_first=(round_num == 1 and len(session.messages) == 0),
                topic=topic,
            )

            # --- Model B พูด ---
            self._do_turn(
                session=session,
                client=self.client_b,
                system_prompt=system_b,
                role=Role.MODEL_B,
                round_num=round_num,
                is_first=False,
                topic=topic,
            )

        # -------- Summary --------
        session.ended_at = datetime.now()

        if self.summarizer:
            console.print(f"\n{'='*60}")
            console.print("[bold]📝 กำลังสรุปบทสนทนา...[/bold]")
            session.summary = self._generate_summary(session)
            console.print(Panel(
                session.summary,
                title="📋 สรุปบทสนทนา",
                border_style="green",
            ))

        return session

    def _do_turn(
        self,
        session: DebateSession,
        client: AIClient,
        system_prompt: str,
        role: Role,
        round_num: int,
        is_first: bool,
        topic: str,
    ):
        """ให้ Model ตัวหนึ่งพูด 1 ครั้ง"""

        console.print(f"\n  [bold cyan]💬 {client.display_name} กำลังคิด...[/bold cyan]")

        # สร้าง conversation history
        history = session.get_conversation_for_model(role)

        # ถ้าเป็นคนแรก ให้เริ่มต้นด้วยการแนะนำหัวข้อ
        if is_first:
            history.append({
                "role": "user",
                "content": (
                    f"สวัสดี! วันนี้เราจะมาคุยกันเรื่อง \"{topic}\" "
                    f"คุณคิดยังไงกับเรื่องนี้? กรุณาเริ่มทักทายและแสดงความเห็น"
                ),
            })

        # เรียก API
        result = client.chat(
            system_prompt=system_prompt,
            messages=history,
        )

        # สร้าง Message object
        msg = Message(
            role=role,
            sender_name=client.display_name,
            content=result["content"],
            round_number=round_num,
            raw_prompt=str(result["prompt_sent"]),
            raw_response=result["raw_response"],
            token_usage=result["token_usage"],
        )

        session.add_message(msg)

        # แสดงผลในตู้ console
        color = "cyan" if role == Role.MODEL_A else "magenta"
        console.print(Panel(
            result["content"],
            title=f"{client.display_name}",
            border_style=color,
            padding=(0, 2),
        ))

        # นับ token
        if result["token_usage"]:
            session.total_tokens_used += result["token_usage"].get(
                "total_tokens", 0
            )

    def _build_system_prompt(
        self,
        persona: str,
        topic: str,
        my_name: str,
        opponent_name: str,
    ) -> str:
        """สร้าง system prompt สำหรับแต่ละ model"""
        return (
            f"{persona}\n\n"
            f"=== กฎการสนทนา ===\n"
            f"- คุณกำลังถกเถียงในหัวข้อ: \"{topic}\"\n"
            f"- คุณชื่อ: {my_name}\n"
            f"- คู่สนทนาของคุณชื่อ: {opponent_name}\n"
            f"- ตอบเป็นภาษาไทยเท่านั้น\n"
            f"- พูดสั้นกระชับ 2-4 ประโยค\n"
            f"- แสดงความเห็นและเหตุผลอย่างชัดเจน\n"
            f"- รับฟังความเห็นอีกฝ่ายและตอบโต้อย่างสุภาพ\n"
            f"- ห้ามพูดซ้ำสิ่งที่ตัวเองเคยพูดไปแล้ว\n"
        )

    def _generate_summary(self, session: DebateSession) -> str:
        """ใช้ AI สรุปบทสนทนา"""

        conversation_text = ""
        for msg in session.messages:
            conversation_text += f"{msg.sender_name}: {msg.content}\n\n"

        summary_prompt = [
            {
                "role": "user",
                "content": (
                    f"ช่วยสรุปบทสนทนาต่อไปนี้เป็นภาษาไทย "
                    f"โดยบอกว่าแต่ละฝ่ายมีจุดยืนอะไร "
                    f"มีเหตุผลอะไรบ้าง และข้อสรุปเป็นอย่างไร\n\n"
                    f"หัวข้อ: {session.topic}\n\n"
                    f"บทสนทนา:\n{conversation_text}"
                ),
            }
        ]

        result = self.summarizer.chat(
            system_prompt="คุณเป็นผู้สรุปบทสนทนา ตอบเป็นภาษาไทย",
            messages=summary_prompt,
        )

        return result["content"]
