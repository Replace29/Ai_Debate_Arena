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
