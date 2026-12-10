import json
import subprocess
import sys
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path

SCRIPT = Path(__file__).with_name("cache-expiry-guard.py")


def stamp(seconds_ago):
    return (datetime.now(UTC) - timedelta(seconds=seconds_ago)).isoformat().replace("+00:00", "Z")


def token_count(seconds_ago, tokens):
    usage = {"input_tokens": tokens, "cached_input_tokens": tokens, "output_tokens": 0}
    return {"timestamp": stamp(seconds_ago), "type": "event_msg",
            "payload": {"type": "token_count", "info": {"last_token_usage": usage}}}


class CacheExpiryGuardTest(unittest.TestCase):
    def run_guard(self, records, session="s"):
        with tempfile.TemporaryDirectory() as directory:
            rollout = Path(directory) / "rollout.jsonl"
            rollout.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
            payload = json.dumps({"session_id": f"test-{session}-{id(records)}", "transcript_path": str(rollout)})
            first = subprocess.run([sys.executable, str(SCRIPT)], input=payload, capture_output=True, text=True, check=False).stdout
            second = subprocess.run([sys.executable, str(SCRIPT)], input=payload, capture_output=True, text=True, check=False).stdout
        return first, second

    def test_blocks_once_after_expired_cache_on_large_context(self):
        first, second = self.run_guard([token_count(7200, 300_000)])
        self.assertEqual(json.loads(first)["decision"], "block")
        self.assertEqual(second, "")

    def test_passes_small_or_recent_sessions(self):
        self.assertEqual(self.run_guard([token_count(7200, 50_000)])[0], "")
        self.assertEqual(self.run_guard([token_count(600, 300_000)])[0], "")

    def test_compaction_resets_context(self):
        compacted = {"timestamp": stamp(7200), "type": "compacted", "payload": {"message": ""}}
        self.assertEqual(self.run_guard([token_count(7300, 300_000), compacted])[0], "")


if __name__ == "__main__":
    unittest.main()
