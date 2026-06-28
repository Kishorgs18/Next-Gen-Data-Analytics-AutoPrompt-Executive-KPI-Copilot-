"""Thin LLM wrapper: turns an AutoPrompt into a real completion.

Degrades gracefully when no API key is set, so the API/bot still respond
(returning the prompt that *would* be sent) instead of crashing.
"""
import os


def get_completion(prompt: str, model: str = "gpt-4o-mini") -> str:
    key = os.getenv("OPENAI_API_KEY")
    if not key or key.startswith("your_"):
        return (
            "[LLM not configured — set OPENAI_API_KEY in .env for a live answer. "
            "AutoPrompt that would be sent:]\n\n" + prompt
        )
    from openai import OpenAI

    client = OpenAI(api_key=key)
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return resp.choices[0].message.content
