"""One bounded post-build check through the real local MCP SDK."""
import asyncio
import hashlib
import json
from pathlib import Path
import re
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(HERE / "joker.py")])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            assert [tool.name for tool in listed.tools] == ["joker.photocraft_gate"]
            fixture = dict(fixture_id="demo", provenance="inferred", scene_depth_mm=900,
                           sample_count=10, declared_sample_limit=20)
            valid = await session.call_tool("joker.photocraft_gate", fixture)
            invalid = await session.call_tool("joker.photocraft_gate", {**fixture, "extra": "ignored?"})
            for response, status in ((valid, "hold"), (invalid, "blocked")):
                assert response.isError == (status == "blocked")
                value = dict(response.structuredContent)
                digest = value.pop("receipt_sha256")
                assert digest == hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                                            ensure_ascii=True).encode("ascii")).hexdigest()
                assert value["status"] == status and value["exit_code"] == 1
                assert value["production_authority"] is False
            assert invalid.structuredContent["fixture"] is None
    # Narrow pattern scan of this source slice, not an exhaustive secret scanner.
    patterns = [r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
                r"\bAKIA[0-9A-Z]{16}\b", r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b",
                r"\bsk-[A-Za-z0-9_-]{20,}\b", r"/(?:workspace|home/agent)/"]
    sources = [HERE / n for n in ("joker.py", "README.md", "requirements.txt", "smoke_test.py")]
    # Patterns are composed above; their own test definitions are not data.
    for file in sources[:-1]:
        assert not any(re.search(p, file.read_text()) for p in patterns), file.name
    for file in sources:
        print(file.name, hashlib.sha256(file.read_bytes()).hexdigest())
    print("tools/list PASS; valid HOLD digest PASS; malformed BLOCKED digest PASS; narrow secret scan PASS")


if __name__ == "__main__":
    asyncio.run(main())
