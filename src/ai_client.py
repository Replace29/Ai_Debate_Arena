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
