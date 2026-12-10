#!/usr/bin/env python3
"""Codex UserPromptSubmit hook: after a break long enough for the prompt cache to expire,
stop the first prompt of a large session once and suggest a new chat or /compact.
Sending the prompt again within RESEND_WINDOW lets it through."""
import json
import os
import sys
import tempfile
import time
from datetime import datetime

CACHE_TTL = 3600  # rollouts show cache hits up to 1h of idle, misses after
MIN_CONTEXT = 100_000
RESEND_WINDOW = 600
TAIL_BYTES = 2_000_000


def last_response(path):
    """Timestamp (epoch) and context size of the last model response; a compaction resets the size."""
    with open(path, "rb") as f:
        f.seek(max(0, os.path.getsize(path) - TAIL_BYTES))
        lines = f.read().splitlines()
    for raw in reversed(lines):
        if b'"token_count"' not in raw and b'"compacted"' not in raw:
            continue
        try:
            o = json.loads(raw)
        except ValueError:
            continue  # first line of the tail may be cut
        ts = datetime.fromisoformat(o["timestamp"].replace("Z", "+00:00")).timestamp()  # noqa: FURB162 - "Z" needs Python 3.11
        if o.get("type") == "compacted":
            return ts, 0
        p = o.get("payload") or {}
        usage = (p.get("info") or {}).get("last_token_usage")
        if p.get("type") == "token_count" and usage:
            return ts, usage.get("input_tokens", 0) + usage.get("output_tokens", 0)
    return None


def main():
    data = json.load(sys.stdin)
    if not data.get("transcript_path"):
        return
    found = last_response(data["transcript_path"])
    if not found:
        return
    ts, ctx = found
    idle = time.time() - ts
    if idle < CACHE_TTL or ctx < MIN_CONTEXT:
        return
    marker = os.path.join(tempfile.gettempdir(), f"codex-cache-guard-{data['session_id']}")
    if os.path.exists(marker) and time.time() - os.path.getmtime(marker) < RESEND_WINDOW:
        os.remove(marker)
        return
    open(marker, "w").close()
    h, m = divmod(int(idle // 60), 60)
    pause = f"{h} ч {m} мин" if h else f"{m} мин"
    reason = (
        f"Перерыв {pause}: кэш промпта истёк, а контекст сессии ~{ctx // 1000}k токенов. "
        "Если продолжить, весь контекст будет обработан заново без кэша.\n"
        "• новый чат — если запрос не связан с этой задачей, или с коротким описанием того, что осталось\n"
        "• /compact — сожмёт контекст (сам один раз прочитает его целиком)\n"
        f"Чтобы продолжить как есть, отправь запрос ещё раз в течение {RESEND_WINDOW // 60} минут."
    )
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:  # noqa: BLE001, S110
        pass  # a broken guard must never stop the user's prompt
