import os
import time
MODEL = "gemini-3.8-flash" 
_client = None
def _get_client():
    """Create the client lazily so tests can import this module without a key."""
    global _client
    if _client is None:
        from google import genai
        _client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    return _client
def call_llm(prompt: str, model: str = MODEL) -> dict:
    start = time.perf_counter()
    resp = _get_client().models.generate_content(model=model, contents=prompt)
    usage = resp.usage_metadata
    return {
        "text": resp.text,
        "prompt_tokens": usage.prompt_token_count,
        "output_tokens": usage.candidates_token_count,
        "thought_tokens": usage.thoughts_token_count,
        "latency_s": round(time.perf_counter() - start, 3),
    }