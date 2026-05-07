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
