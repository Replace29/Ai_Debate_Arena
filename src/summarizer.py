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
