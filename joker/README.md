# Joker — public preview

Joker is a small local MCP tool that checks the structure of declared test-fixture observations and returns a reproducible SHA-256 receipt. This is not a complete asset-validation or rendering product.

## Start locally

Use Python 3.11+ and, from this directory, run:

```sh
python -m venv .venv && .venv/bin/python -m pip install -r requirements.txt && .venv/bin/python joker.py
```

The first install downloads the pinned MCP SDK and its dependencies if they are not cached. Subsequent use is local stdio; no hosted API, payment, account, or credential is required. The process communicates with an MCP client on stdin/stdout; it is not a web page. On Windows, substitute `.venv\Scripts\python.exe` for the interpreter path. The command is not a license grant. No project license has been selected for this preview.

## MCP client configuration

Replace the two placeholders with paths on your computer; use your client's MCP configuration mechanism if it differs:

```json
{"mcpServers":{"joker":{"command":"/YOUR/JOKER/.venv/bin/python","args":["/YOUR/JOKER/joker.py"]}}}
```

Copy and paste into your agent after connecting:

> Discover the local Joker MCP tools. Call joker.photocraft_gate with fixture_id "demo", provenance "inferred", scene_depth_mm 900, sample_count 10 and declared_sample_limit 20. Return the status, reasons and receipt_sha256 exactly. Treat HOLD or BLOCKED as non-approval. Never execute code or claim an actual render was verified.

## What the result means

The input is a declaration, not measured evidence. All well-formed requests receive **hold**; malformed/unknown calls are **blocked**. Numeric thresholds are illustrative fixture rules. Status vocabulary is closed: ready, review, hold, blocked, matched, quarantined, informational; this preview emits only hold and blocked. Every receipt has exit_code 1 and no production authority. The digest hashes the output payload (before adding receipt_sha256), serialized as ASCII JSON with sorted keys and compact separators. It is not a signature, timestamp, durable ledger, attestation, or authorization. Malformed inputs are not echoed. No asset, GPU, live rendering, network service, authentication, HTTPS, billing, or production release is provided. Never expose this local preview as a remote service without an independent security review.

## Quick check

In an environment with the dependency installed, run `python smoke_test.py`. It opens one local stdio MCP session, lists tools and checks one valid and one invalid request.
