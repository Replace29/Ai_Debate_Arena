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
