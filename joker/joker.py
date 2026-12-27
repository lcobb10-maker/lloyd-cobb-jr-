"""Public local fixture evaluator, not a production or actual rendering gate."""
import asyncio
import hashlib
import json
import re

from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

STATUS = ("ready", "review", "hold", "blocked", "matched", "quarantined", "informational")
FIELDS = {
    "fixture_id": {"type": "string", "pattern": "^[a-z0-9][a-z0-9_-]{0,47}$(?![\\s\\S])"},
    "provenance": {"type": "string", "enum": ["inferred", "reconstructed", "unknown"]},
    "scene_depth_mm": {"type": "integer", "minimum": 0, "maximum": 100000},
    "sample_count": {"type": "integer", "minimum": 0, "maximum": 10000},
    "declared_sample_limit": {"type": "integer", "minimum": 1, "maximum": 10000},
}
INPUT = {"type": "object", "properties": FIELDS, "required": list(FIELDS),
         "additionalProperties": False}
SERVER = Server("joker-public-preview")


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("ascii")


def receipt(arguments):
    # Exact types; JSON Schema alone would accept integral floats as integers.
    valid = (
        type(arguments) is dict and set(arguments) == set(FIELDS)
        and type(arguments["fixture_id"]) is str
        and re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,47}", arguments["fixture_id"]) is not None
        and type(arguments["provenance"]) is str
        and arguments["provenance"] in FIELDS["provenance"]["enum"]
        and all(type(arguments[key]) is int and FIELDS[key]["minimum"] <= arguments[key]
                <= FIELDS[key]["maximum"] for key in ("scene_depth_mm", "sample_count", "declared_sample_limit"))
    )
    if not valid:
        payload = {"format": "joker.fixture.v1", "status": "blocked",
                   "fixture": None, "reasons": ["INVALID_FIXTURE"],
                   "exit_code": 1, "production_authority": False}
    else:
        reasons = ["UNVERIFIED_FIXTURE_ONLY"]
        if arguments["scene_depth_mm"] <= 600:
            reasons.append("DECLARED_DEPTH_NOT_ABOVE_600_MM")
        if not 0 < arguments["sample_count"] <= arguments["declared_sample_limit"]:
            reasons.append("DECLARED_SAMPLE_BOUND_FAILED")
        if arguments["provenance"] == "unknown":
            reasons.append("PROVENANCE_UNDECLARED")
        payload = {"format": "joker.fixture.v1", "status": "hold",
                   "fixture": dict(arguments), "reasons": reasons, "exit_code": 1,
                   "production_authority": False}
    assert payload["status"] in STATUS
    return {**payload, "receipt_sha256": hashlib.sha256(canonical(payload)).hexdigest()}


@SERVER.list_tools()
async def list_tools():
    return [types.Tool(
        name="joker.photocraft_gate",
        description="Validate declared synthetic fixture inputs and return a deterministic HOLD or BLOCKED digest. Never proves asset quality.",
        inputSchema=INPUT,
    )]


@SERVER.call_tool(validate_input=False)
async def call_tool(name, arguments):
    result = receipt(arguments if name == "joker.photocraft_gate" else None)
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=canonical(result).decode("ascii"))],
        structuredContent=result,
        isError=result["status"] == "blocked",
    )


async def main():
    async with stdio_server() as (read, write):
        await SERVER.run(read, write, SERVER.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
