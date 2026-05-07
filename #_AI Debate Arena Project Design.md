# Conversation
- conversationId: db807f86-5219-4cd1-b7a4-c6293775d9e0
- endpoint: anthropic
- title: # AI Debate Arena Project Design
- exportAt: 15:17:33 GMT+0700 (Indochina Time)

## Options
- presetId: null
- model: claude-opus-4-6
- resendFiles: true
- maxContextTokens: 828400
- endpoint: anthropic
- endpointType: undefined
- title: # AI Debate Arena Project Design

## History
**User**
ช่วยออกแบบ project ทำให้ Ai 2 Model คุย/ถก กันภายใต้ topic ที่ส่งให้ , เบื้องต้นจะทดสอบกับ model จาก thaillm ก่อน , มี endpoint url และ api key ให้ , โดยให้เขียนข้อมูลลงใน .md file , เพื่อดูว่าคุยอะไรกัน , log prompt ที่ส่งหากัน ทำเป็น format ที่อ่านง่าย รู้ว่าใครส่ง , สุดท้าย สรุปให้เป็นภาษาไทย เช่น Ai Model xxx : สวัสดี 
Ai Model ZZZ : สวัสดี เธอชื่ออะไร
Ai Model xxx : ฉันชื่อ xxx , วันนี้เป็นยังไงบ้าง
Ai Model ZZZ : เป็นวันที่ดี , อยากชวนคุยเรื่อง การเลือกสัตว์เลี้ยงในบ้านระหว่าง หมา กับ แมว เธอคิดว่าควรเลี้ยงอะไรดี
Ai Model xxx : ฉันคิดว่าหมานะ แล้วเธอหล่ะ
Ai Model ZZZ : ฉันคิดว่า แมว เพราะ .........


**Claude**
{"type":"think","think":"The user wants me to design a project where two AI models have a conversation/debate with each other on a given topic. Let me break down the requirements:\n\n1. Two AI models chat/debate under a given topic\n2. Initially testing with ThaiLLM models\n3. Has endpoint URL and API key\n4. Write output to .md file\n5. Log prompts sent between them in a readable format\n6. Know who sent what\n7. Final summary in Thai\n\nLet me design a comprehensive project structure and code for this.\n\nI'll create:\n1. Project structure\n2. Configuration file\n3. Main orchestrator\n4. AI client module\n\n\n5. Markdown writer\n6. Summary generator\n\nI'm thinking through the conversation flow: the user provides a topic, each AI model gets a system prompt to take a different perspective, they alternate messages while seeing the full history, and after N rounds I generate a summary and write everything to markdown. Now I'm sketching out the project architecture with proper separation of concerns—configuration handling, API interactions, file writing, and summary generation all as distinct modules.\n\nSetting up the project structure..."}


**Claude**
# 🤖 AI Debate Arena - Project Design

## Project Structure

```
ai-debate-arena/
├── .env                     # API keys & endpoints
├── .env.example             # ตัวอย่าง env
├── config.yaml              # ตั้งค่า models, rounds, personas
├── requirements.txt
├── README.md
├── main.py                  # Entry point
├── src/
│   ├── __init__.py
│   ├── ai_client.py         # เรียก API ของแต่ละ model
│   ├── orchestrator.py      # ควบคุมการสนทนา
│   ├── md_writer.py         # เขียนผลลงไฟล์ .md
│   ├── summarizer.py        # สรุปบทสนทนา
│   └── models.py            # Data classes
└── outputs/                 # โฟลเดอร์เก็บผลลัพธ์
    └── .gitkeep
```

---

## ไฟล์ทั้งหมด

### `.env.example`

```env
# ============================================
# AI Model A (ThaiLLM - Model 1)
# ============================================
MODEL_A_API_KEY=your-api-key-here
MODEL_A_ENDPOINT=https://api.thaillm.com/v1/chat/completions
MODEL_A_MODEL_NAME=typhoon-v1.5x-70b-instruct

# ============================================
# AI Model B (ThaiLLM - Model 2)
# ============================================
MODEL_B_API_KEY=your-api-key-here
MODEL_B_ENDPOINT=https://api.thaillm.com/v1/chat/completions
MODEL_B_MODEL_NAME=typhoon-v1.5x-70b-instruct

# ============================================
# Summarizer Model (ใช้สรุปบทสนทนา)
# ============================================
SUMMARIZER_API_KEY=your-api-key-here
SUMMARIZER_ENDPOINT=https://api.thaillm.com/v1/chat/completions
SUMMARIZER_MODEL_NAME=typhoon-v1.5x-70b-instruct
```

---

### `config.yaml`

```yaml
# ============================================
# AI Debate Arena Configuration
# ============================================

debate:
  # หัวข้อสนทนา (สามารถ override ผ่าน CLI ได้)
  default_topic: "ระหว่างเลี้ยงหมากับแมว อะไรดีกว่ากัน"

  # จำนวนรอบสนทนา (1 รอบ = แต่ละคนพูด 1 ครั้ง)
  max_rounds: 5

  # ภาษาหลักในการสนทนา
  language: "thai"

# ============================================
# Model A Configuration
# ============================================
model_a:
  display_name: "🐕 น้องหมา (Model A)"
  short_name: "ModelA"
  persona: |
    คุณชื่อ "น้องหมา" คุณเป็นคนที่มีความคิดเห็นชัดเจน ชอบถกเถียงอย่างมีเหตุผล
    คุณต้องตอบเป็นภาษาไทยเสมอ พูดสั้นกระชับ ไม่เกิน 3-4 ประโยค
    คุณมีบุคลิกเป็นมิตร แต่ยืนยันในจุดยืนของตัวเอง
  temperature: 0.8
  max_tokens: 300

# ============================================
# Model B Configuration
# ============================================
model_b:
  display_name: "🐱 น้องแมว (Model B)"
  short_name: "ModelB"
  persona: |
    คุณชื่อ "น้องแมว" คุณเป็นคนที่มีความคิดเห็นชัดเจน ชอบถกเถียงอย่างมีเหตุผล
    คุณต้องตอบเป็นภาษาไทยเสมอ พูดสั้นกระชับ ไม่เกิน 3-4 ประโยค
    คุณมีบุคลิกสุภาพ ใจเย็น แต่มีเหตุผลหนักแน่น
  temperature: 0.8
  max_tokens: 300

# ============================================
# Output Configuration
# ============================================
output:
  directory: "outputs"
  filename_format: "debate_{topic}_{timestamp}.md"
  include_raw_log: true
  include_summary: true
  include_metadata: true
```

---

### `requirements.txt`

```txt
httpx>=0.27.0
python-dotenv>=1.0.0
pyyaml>=6.0.1
rich>=13.7.0
click>=8.1.0
```

---

### `src/__init__.py`

```python
"""AI Debate Arena - ให้ AI 2 ตัวคุยกัน"""
__version__ = "1.0.0"
```

---

### `src/models.py`

```python
"""Data models สำหรับระบบ debate"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class Role(str, Enum):
    SYSTEM = "system"
    MODEL_A = "model_a"
    MODEL_B = "model_b"
    NARRATOR = "narrator"


@dataclass
class Message:
    """ข้อความแต่ละรอบ"""
    role: Role
    sender_name: str
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    round_number: int = 0
    raw_prompt: Optional[str] = None        # prompt ที่ส่งไป API
    raw_response: Optional[dict] = None     # response ดิบจาก API
    token_usage: Optional[dict] = None      # จำนวน token ที่ใช้


@dataclass
class DebateSession:
    """Session การสนทนาทั้งหมด"""
    session_id: str
    topic: str
    model_a_name: str
    model_b_name: str
    model_a_config: dict
    model_b_config: dict
    messages: list[Message] = field(default_factory=list)
    summary: str = ""
    started_at: datetime = field(default_factory=datetime.now)
    ended_at: Optional[datetime] = None
    total_tokens_used: int = 0

    def add_message(self, message: Message):
        self.messages.append(message)

    def get_conversation_for_model(self, target_role: Role) -> list[dict]:
        """
        สร้าง conversation history ในรูปแบบ OpenAI messages
        สำหรับส่งให้ model ตัวหนึ่งอ่าน
        """
        formatted = []
        for msg in self.messages:
            if msg.role == Role.SYSTEM:
                continue
            if msg.role == target_role:
                formatted.append({
                    "role": "assistant",
                    "content": msg.content
                })
            else:
                formatted.append({
                    "role": "user",
                    "content": f"[{msg.sender_name}]: {msg.content}"
                })
        return formatted
```

---

### `src/ai_client.py`

```python
"""HTTP Client สำหรับเรียก AI API"""

import httpx
import time
from typing import Optional
from rich.console import Console

console = Console()


class AIClient:
    """Client สำหรับเรียก OpenAI-compatible API"""

    def __init__(
        self,
        api_key: str,
        endpoint: str,
        model_name: str,
        display_name: str,
        temperature: float = 0.8,
        max_tokens: int = 300,
        timeout: float = 60.0,
    ):
        self.api_key = api_key
        self.endpoint = endpoint
        self.model_name = model_name
        self.display_name = display_name
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout

        self.client = httpx.Client(
            timeout=timeout,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
        )

    def chat(
        self,
        system_prompt: str,
        messages: list[dict],
        retry_count: int = 3,
    ) -> dict:
        """
        ส่ง chat completion request

        Returns:
            dict with keys: content, raw_response, token_usage, prompt_sent
        """
        full_messages = [
            {"role": "system", "content": system_prompt},
            *messages,
        ]

        payload = {
            "model": self.model_name,
            "messages": full_messages,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

        for attempt in range(retry_count):
            try:
                console.print(
                    f"  [dim]📡 Calling {self.display_name} "
                    f"(attempt {attempt + 1})...[/dim]"
                )

                start_time = time.time()
                response = self.client.post(self.endpoint, json=payload)
                elapsed = time.time() - start_time

                response.raise_for_status()
                data = response.json()

                content = data["choices"][0]["message"]["content"].strip()
                token_usage = data.get("usage", {})

                console.print(
                    f"  [green]✅ Response received "
                    f"({elapsed:.1f}s, "
                    f"{token_usage.get('total_tokens', '?')} tokens)[/green]"
                )

                return {
                    "content": content,
                    "raw_response": data,
                    "token_usage": token_usage,
                    "prompt_sent": full_messages,
                }

            except httpx.HTTPStatusError as e:
                console.print(
                    f"  [red]❌ HTTP Error {e.response.status_code}: "
                    f"{e.response.text}[/red]"
                )
                if attempt < retry_count - 1:
                    wait = 2 ** attempt
                    console.print(f"  [yellow]⏳ Retrying in {wait}s...[/yellow]")
                    time.sleep(wait)
                else:
                    raise

            except httpx.RequestError as e:
                console.print(f"  [red]❌ Request Error: {e}[/red]")
                if attempt < retry_count - 1:
                    wait = 2 ** attempt
                    console.print(f"  [yellow]⏳ Retrying in {wait}s...[/yellow]")
                    time.sleep(wait)
                else:
                    raise

    def close(self):
        self.client.close()
```

---

### `src/orchestrator.py`

```python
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
```

---

### `src/md_writer.py`

```python
"""Markdown Writer - เขียนผลลัพธ์ลงไฟล์ .md"""

import os
import json
import re
from datetime import datetime
from .models import DebateSession, Role


class MarkdownWriter:
    """เขียน debate session ลงไฟล์ Markdown"""

    def __init__(self, output_dir: str = "outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def write(
        self,
        session: DebateSession,
        include_raw_log: bool = True,
        include_metadata: bool = True,
    ) -> str:
        """
        เขียนไฟล์ .md

        Returns:
            path ของไฟล์ที่สร้าง
        """
        # สร้างชื่อไฟล์
        safe_topic = re.sub(r'[^\w\s-]', '', session.topic)[:30].strip()
        safe_topic = re.sub(r'\s+', '_', safe_topic)
        timestamp = session.started_at.strftime("%Y%m%d_%H%M%S")
        filename = f"debate_{safe_topic}_{timestamp}.md"
        filepath = os.path.join(self.output_dir, filename)

        lines = []

        # ============================================
        # HEADER
        # ============================================
        lines.append(f"# 🏟️ AI Debate Arena")
        lines.append(f"")
        lines.append(f"## 📋 ข้อมูลเบื้องต้น")
        lines.append(f"")
        lines.append(f"| รายการ | ค่า |")
        lines.append(f"|--------|-----|")
        lines.append(f"| **หัวข้อ** | {session.topic} |")
        lines.append(f"| **Session ID** | `{session.session_id}` |")
        lines.append(f"| **ผู้เข้าร่วม A** | {session.model_a_name} |")
        lines.append(f"| **ผู้เข้าร่วม B** | {session.model_b_name} |")
        lines.append(
            f"| **เริ่มเมื่อ** | "
            f"{session.started_at.strftime('%Y-%m-%d %H:%M:%S')} |"
        )
        if session.ended_at:
            lines.append(
                f"| **สิ้นสุดเมื่อ** | "
                f"{session.ended_at.strftime('%Y-%m-%d %H:%M:%S')} |"
            )
            duration = session.ended_at - session.started_at
            lines.append(
                f"| **ระยะเวลา** | {duration.total_seconds():.0f} วินาที |"
            )
        lines.append(f"| **จำนวนข้อความ** | {len(session.messages)} |")
        lines.append(f"| **Token ทั้งหมด** | {session.total_tokens_used:,} |")
        lines.append(f"")

        # ============================================
        # MODEL METADATA
        # ============================================
        if include_metadata:
            lines.append(f"## ⚙️ Model Configuration")
            lines.append(f"")
            lines.append(f"### {session.model_a_name}")
            lines.append(f"```json")
            lines.append(json.dumps(session.model_a_config, indent=2, ensure_ascii=False))
            lines.append(f"```")
            lines.append(f"")
            lines.append(f"### {session.model_b_name}")
            lines.append(f"```json")
            lines.append(json.dumps(session.model_b_config, indent=2, ensure_ascii=False))
            lines.append(f"```")
            lines.append(f"")

        # ============================================
        # CONVERSATION LOG (อ่านง่าย)
        # ============================================
        lines.append(f"---")
        lines.append(f"")
        lines.append(f"## 💬 บทสนทนา")
        lines.append(f"")

        current_round = 0
        for msg in session.messages:
            if msg.round_number != current_round:
                current_round = msg.round_number
                lines.append(f"### 📢 รอบที่ {current_round}")
                lines.append(f"")

            # เลือก emoji ตาม role
            if msg.role == Role.MODEL_A:
                icon = "🟦"
                style = "**"
            else:
                icon = "🟥"
                style = "**"

            timestamp_str = msg.timestamp.strftime("%H:%M:%S")

            lines.append(
                f"> {icon} {style}{msg.sender_name}{style} "
                f"`[{timestamp_str}]`"
            )
            lines.append(f"> ")
            # indent content
            for line in msg.content.split("\n"):
                lines.append(f"> {line}")
            lines.append(f"")

            if msg.token_usage:
                prompt_tokens = msg.token_usage.get("prompt_tokens", "?")
                completion_tokens = msg.token_usage.get("completion_tokens", "?")
                lines.append(
                    f"<sub>📊 tokens: "
                    f"prompt={prompt_tokens}, "
                    f"completion={completion_tokens}</sub>"
                )
                lines.append(f"")

        # ============================================
        # SUMMARY
        # ============================================
        if session.summary:
            lines.append(f"---")
            lines.append(f"")
            lines.append(f"## 📝 สรุปบทสนทนา")
            lines.append(f"")
            lines.append(session.summary)
            lines.append(f"")

        # ============================================
        # RAW LOG (สำหรับ debug)
        # ============================================
        if include_raw_log:
            lines.append(f"---")
            lines.append(f"")
            lines.append(f"## 🔧 Raw Prompt Log (Debug)")
            lines.append(f"")
            lines.append(
                f"<details>"
            )
            lines.append(
                f"<summary>คลิกเพื่อดู prompt ทั้งหมดที่ส่งไป API</summary>"
            )
            lines.append(f"")

            for i, msg in enumerate(session.messages, 1):
                lines.append(f"### Message #{i} — {msg.sender_name}")
                lines.append(f"")
                lines.append(f"**Round:** {msg.round_number}")
                lines.append(f"**Timestamp:** {msg.timestamp.isoformat()}")
                lines.append(f"")

                # Prompt ที่ส่งไป
                lines.append(f"**Prompt ที่ส่งไป API:**")
                lines.append(f"```json")
                if msg.raw_prompt:
                    try:
                        formatted = json.dumps(
                            json.loads(msg.raw_prompt.replace("'", '"')),
                            indent=2,
                            ensure_ascii=False,
                        )
                        lines.append(formatted)
                    except (json.JSONDecodeError, Exception):
                        lines.append(msg.raw_prompt)
                lines.append(f"```")
                lines.append(f"")

                # Response ดิบ
                lines.append(f"**Response จาก API:**")
                lines.append(f"```json")
                if msg.raw_response:
                    lines.append(
                        json.dumps(
                            msg.raw_response,
                            indent=2,
                            ensure_ascii=False,
                        )
                    )
                lines.append(f"```")
                lines.append(f"")
                lines.append(f"---")
                lines.append(f"")

            lines.append(f"</details>")
            lines.append(f"")

        # ============================================
        # FOOTER
        # ============================================
        lines.append(f"---")
        lines.append(
            f"*Generated by AI Debate Arena v1.0.0 | "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*"
        )

        # เขียนไฟล์
        content = "\n".join(lines)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return filepath
```

---

### `src/summarizer.py`

```python
"""Summarizer - สรุปบทสนทนาอัตโนมัติ (สำรองกรณีไม่ใช้ AI)"""

from .models import DebateSession


def simple_summary(session: DebateSession) -> str:
    """
    สร้างสรุปอย่างง่ายโดยไม่ต้องใช้ AI
    (ใช้เป็น fallback กรณี summarizer model ไม่พร้อม)
    """
    lines = []
    lines.append(f"## สรุปบทสนทนา: {session.topic}")
    lines.append(f"")
    lines.append(f"### ผู้เข้าร่วม")
    lines.append(f"- **{session.model_a_name}**")
    lines.append(f"- **{session.model_b_name}**")
    lines.append(f"")
    lines.append(f"### ไฮไลท์การสนทนา")

    for msg in session.messages:
        short = msg.content[:100] + ("..." if len(msg.content) > 100 else "")
        lines.append(f"- **{msg.sender_name}** (รอบ {msg.round_number}): {short}")

    lines.append(f"")
    lines.append(f"### สถิติ")
    lines.append(f"- จำนวนข้อความทั้งหมด: {len(session.messages)}")
    lines.append(f"- Token ที่ใช้ทั้งหมด: {session.total_tokens_used:,}")

    return "\n".join(lines)
```

---

### `main.py`

```python
#!/usr/bin/env python3
"""
🏟️ AI Debate Arena
ให้ AI 2 ตัวคุย/ถกเถียงกันภายใต้หัวข้อที่กำหนด

Usage:
    python main.py
    python main.py --topic "หมา vs แมว"
    python main.py --topic "Python vs JavaScript" --rounds 3
"""

import os
import sys
import yaml
import click
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from src.ai_client import AIClient
from src.orchestrator import DebateOrchestrator
from src.md_writer import MarkdownWriter
from src.summarizer import simple_summary

console = Console()


def load_config() -> dict:
    """โหลด config.yaml"""
    config_path = os.path.join(os.path.dirname(__file__), "config.yaml")
    if not os.path.exists(config_path):
        console.print("[red]❌ ไม่พบ config.yaml[/red]")
        sys.exit(1)

    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def create_client(
    env_prefix: str,
    model_config: dict,
) -> AIClient:
    """สร้าง AIClient จาก env + config"""

    api_key = os.getenv(f"{env_prefix}_API_KEY")
    endpoint = os.getenv(f"{env_prefix}_ENDPOINT")
    model_name = os.getenv(f"{env_prefix}_MODEL_NAME")

    if not all([api_key, endpoint, model_name]):
        console.print(
            f"[red]❌ ไม่พบ environment variables สำหรับ {env_prefix}[/red]"
        )
        console.print(
            f"[yellow]กรุณาตั้งค่า {env_prefix}_API_KEY, "
            f"{env_prefix}_ENDPOINT, {env_prefix}_MODEL_NAME ใน .env[/yellow]"
        )
        sys.exit(1)

    return AIClient(
        api_key=api_key,
        endpoint=endpoint,
        model_name=model_name,
        display_name=model_config.get("display_name", env_prefix),
        temperature=model_config.get("temperature", 0.8),
        max_tokens=model_config.get("max_tokens", 300),
    )


@click.command()
@click.option(
    "--topic", "-t",
    default=None,
    help="หัวข้อสนทนา",
)
@click.option(
    "--rounds", "-r",
    default=None,
    type=int,
    help="จำนวนรอบสนทนา",
)
@click.option(
    "--no-summary",
    is_flag=True,
    help="ไม่ต้องสรุป",
)
@click.option(
    "--no-raw-log",
    is_flag=True,
    help="ไม่แสดง raw log ในไฟล์ .md",
)
def main(topic, rounds, no_summary, no_raw_log):
    """🏟️ AI Debate Arena - ให้ AI 2 ตัวคุยกัน"""

    # -------- Load env & config --------
    load_dotenv()
    config = load_config()

    topic = topic or config["debate"]["default_topic"]
    max_rounds = rounds or config["debate"]["max_rounds"]

    # -------- Welcome --------
    console.print(Panel(
        "[bold]🏟️ AI Debate Arena[/bold]\n"
        "ระบบให้ AI 2 ตัว คุย/ถกเถียงกัน",
        border_style="bright_yellow",
    ))

    # -------- Create clients --------
    console.print("[dim]🔧 กำลังเตรียม AI Models...[/dim]")

    client_a = create_client("MODEL_A", config["model_a"])
    client_b = create_client("MODEL_B", config["model_b"])

    summarizer_client = None
    if not no_summary:
        try:
            summarizer_client = create_client(
                "SUMMARIZER", config.get("model_a", {})
            )
        except SystemExit:
            console.print(
                "[yellow]⚠️ ไม่พบ SUMMARIZER config, "
                "จะใช้ simple summary แทน[/yellow]"
            )

    # -------- Run debate --------
    try:
        orchestrator = DebateOrchestrator(
            client_a=client_a,
            client_b=client_b,
            persona_a=config["model_a"]["persona"],
            persona_b=config["model_b"]["persona"],
            summarizer_client=summarizer_client,
        )

        session = orchestrator.run_debate(
            topic=topic,
            max_rounds=max_rounds,
        )

        # ถ้าไม่มี AI summary ให้ใช้ simple
        if not session.summary and not no_summary:
            session.summary = simple_summary(session)

        # -------- Write output --------
        console.print(f"\n[dim]📝 กำลังเขียนไฟล์ผลลัพธ์...[/dim]")

        writer = MarkdownWriter(
            output_dir=config["output"]["directory"]
        )
        filepath = writer.write(
            session=session,
            include_raw_log=not no_raw_log,
            include_metadata=config["output"].get("include_metadata", True),
        )

        console.print(Panel(
            f"[green]✅ เสร็จสิ้น![/green]\n\n"
            f"📄 ไฟล์ผลลัพธ์: [bold]{filepath}[/bold]\n"
            f"💬 จำนวนข้อความ: {len(session.messages)}\n"
            f"📊 Token ทั้งหมด: {session.total_tokens_used:,}\n",
            title="🎉 สรุป",
            border_style="green",
        ))

    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ ยกเลิกโดยผู้ใช้[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ เกิดข้อผิดพลาด: {e}[/red]")
        raise
    finally:
        client_a.close()
        client_b.close()
        if summarizer_client:
            summarizer_client.close()


if __name__ == "__main__":
    main()
```

---

### `README.md`

````markdown
# 🏟️ AI Debate Arena

ระบบให้ AI 2 ตัว **คุย/ถกเถียงกัน** ภายใต้หัวข้อที่กำหนด
พร้อม log บทสนทนาทั้งหมดลงไฟล์ `.md` ที่อ่านง่าย

## ✨ Features

- 🤖 ให้ AI 2 Model สนทนากันอัตโนมัติ
- 📝 บันทึกบทสนทนาในรูปแบบ Markdown
- 🔍 Log prompt/response ที่ส่งหากัน
- 📊 สรุปบทสนทนาโดย AI
- ⚙️ ตั้งค่า persona, temperature, รอบได้

## 🚀 Quick Start

```bash
# 1. Clone & เข้าโปรเจค
cd ai-debate-arena

# 2. สร้าง virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# 3. ติดตั้ง dependencies
pip install -r requirements.txt

# 4. ตั้งค่า API keys
cp .env.example .env
# แก้ไข .env ใส่ API keys

# 5. รัน!
python main.py --topic "หมา vs แมว" --rounds 5
```

## 📁 Output ตัวอย่าง

ไฟล์จะถูกสร้างใน `outputs/` เช่น:
`outputs/debate_หมา_vs_แมว_20250101_143022.md`
````

---

## 📄 ตัวอย่าง Output `.md` ที่จะได้

```markdown
# 🏟️ AI Debate Arena

## 📋 ข้อมูลเบื้องต้น

| รายการ | ค่า |
|--------|-----|
| **หัวข้อ** | ระหว่างเลี้ยงหมากับแมว อะไรดีกว่ากัน |
| **Session ID** | `a1b2c3d4` |
| **ผู้เข้าร่วม A** | 🐕 น้องหมา (Model A) |
| **ผู้เข้าร่วม B** | 🐱 น้องแมว (Model B) |
| **เริ่มเมื่อ** | 2025-01-15 14:30:22 |
| **สิ้นสุดเมื่อ** | 2025-01-15 14:32:45 |
| **ระยะเวลา** | 143 วินาที |
| **จำนวนข้อความ** | 10 |
| **Token ทั้งหมด** | 4,521 |

---

## 💬 บทสนทนา

### 📢 รอบที่ 1

> 🟦 **🐕 น้องหมา (Model A)** `[14:30:25]`
>
> สวัสดีค่ะ! ฉันชื่อน้องหมา วันนี้อยากชวนคุยเรื่อง
> การเลี้ยงสัตว์ ฉันคิดว่าหมาเป็นสัตว์เลี้ยงที่ดีที่สุด
> เพราะซื่อสัตย์ จงรักภักดี และเป็นเพื่อนที่ดีค่ะ

📊 tokens: prompt=150, completion=82

> 🟥 **🐱 น้องแมว (Model B)** `[14:30:38]`
>
> สวัสดีค่ะน้องหมา ฉันชื่อน้องแมว ต้องไม่เห็นด้วยนะคะ
> แมวเลี้ยงง่ายกว่ามาก ไม่ต้องพาไปเดินเล่น ดูแลตัวเอง
> ได้ดี แถมยังนิสัยน่ารักอีกด้วยค่ะ

📊 tokens: prompt=245, completion=79

### 📢 รอบที่ 2

> 🟦 **🐕 น้องหมา (Model A)** `[14:30:52]`
>
> เลี้ยงง่ายก็จริง แต่หมามีข้อดีที่แมวไม่มีนะ คือ
> สามารถฝึกได้ เฝ้าบ้านได้ แถมยังช่วยออกกำลังกาย
> เวลาพาไปเดินเล่นอีกด้วย ดีต่อสุขภาพเจ้าของมากค่ะ

...

---

## 📝 สรุปบทสนทนา

บทสนทนานี้เป็นการถกเถียงระหว่าง น้องหมา และ น้องแมว
ในหัวข้อ "ระหว่างเลี้ยงหมากับแมว อะไรดีกว่ากัน"

**จุดยืนของน้องหมา:** สนับสนุนการเลี้ยงหมา โดยให้เหตุผล
เรื่องความซื่อสัตย์ ฝึกได้ เฝ้าบ้าน ช่วยออกกำลังกาย

**จุดยืนของน้องแมว:** สนับสนุนการเลี้ยงแมว โดยให้เหตุผล
เรื่องดูแลง่าย พื้นที่น้อย อิสระ สะอาด

**สรุป:** ทั้งสองฝ่ายมีเหตุผลดี ขึ้นอยู่กับไลฟ์สไตล์ของผู้เลี้ยง

---

## 🔧 Raw Prompt Log (Debug)

<details>
<summary>คลิกเพื่อดู prompt ทั้งหมดที่ส่งไป API</summary>
...
</details>
```

---

## 🔄 Flow Diagram

```
┌──────────────────────────────────────────────────────┐
│                    main.py (CLI)                     │
│  ผู้ใช้ระบุ --topic "หมา vs แมว" --rounds 5         │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│              DebateOrchestrator                       │
│                                                      │
│  for round in 1..5:                                  │
│    ┌─────────────────────────────────────────┐       │
│    │  Round N                                │       │
│    │                                         │       │
│    │  1) Build history for Model A           │       │
│    │  2) Call Model A API ──────────┐        │       │
│    │  3) Store response             │        │       │
│    │                                ▼        │       │
│    │                         ┌───────────┐   │       │
│    │                         │ ThaiLLM   │   │       │
│    │                         │ API (A)   │   │       │
│    │                         └───────────┘   │       │
│    │                                         │       │
│    │  4) Build history for Model B           │       │
│    │  5) Call Model B API ──────────┐        │       │
│    │  6) Store response             │        │       │
│    │                                ▼        │       │
│    │                         ┌───────────┐   │       │
│    │                         │ ThaiLLM   │   │       │
│    │                         │ API (B)   │   │       │
│    │                         └───────────┘   │       │
│    └─────────────────────────────────────────┘       │
│                                                      │
│  Call Summarizer API                                 │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│              MarkdownWriter                           │
│                                                      │
│  📄 outputs/debate_หมา_vs_แมว_20250115_143022.md    │
│                                                      │
│  ├── 📋 ข้อมูลเบื้องต้น (ตาราง)                     │
│  ├── ⚙️ Model Config                                │
│  ├── 💬 บทสนทนา (อ่านง่าย)                          │
│  ├── 📝 สรุป (ภาษาไทย)                              │
│  └── 🔧 Raw Log (collapsible)                       │
└──────────────────────────────────────────────────────┘
```

---

## ⚡ วิธีรันทดสอบ

```bash
# ตั้งค่า .env ก่อน
cp .env.example .env
# แก้ไขใส่ API key จาก ThaiLLM

# รันปกติ
python main.py --topic "ระหว่างเลี้ยงหมากับแมว อะไรดีกว่ากัน"

# กำหนดจำนวนรอบ
python main.py -t "Python vs JavaScript" -r 3

# ไม่ต้องสรุป + ไม่มี raw log
python main.py -t "กาแฟร้อน vs กาแฟเย็น" --no-summary --no-raw-log
```

คัดลอกไฟล์ทั้งหมดนี้ลง project แล้วใส่ API key ใน `.env` ก็รันได้เลยครับ 🎉


