import time
import logging
import openai


def chat_completion(*, model: str, messages: list, temperature: float = 0.2, max_tokens: int = 300, retries: int = 3, backoff_base: float = 1.0):
    """OpenAI ChatCompletion 래퍼: 안정적인 재시도 로직으로 API 호출을 중앙화합니다."""
    last_exc = None
    for attempt in range(1, retries + 1):
        try:
            resp = openai.ChatCompletion.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return resp
        except Exception as e:
            logging.warning(f"LLM call failed (attempt {attempt}): {e}")
            last_exc = e
            time.sleep(backoff_base * (2 ** (attempt - 1)))
    logging.error("LLM call failed after retries")
    raise last_exc


