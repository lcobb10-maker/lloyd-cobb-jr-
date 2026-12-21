# One Shape, Many Choices

![Geometry reuse engineering evidence chart](evidence.svg)

**Release and performance engineering · original synthetic geometry · standard-library Python**

A repeated cube need not carry 400 separate copies of its mesh. An instanced representation can retain one local geometry template and 400 translations, stable object IDs and material identifiers. The important condition is exact reconstruction and correct selection behavior.

### Reproduce

Run `python3 demo.py` using Python 3.10 or newer. The script generates the 400-object fixture, runs 10 test methods and benchmarks 40 alternating-order samples for each operation. `benchmark.json` is regenerated; timing varies by device.

### Actual recorded measurements

| Metric | Expanded | Instanced |
| --- | ---: | ---: |
| Uncompressed JSON bytes | 94,519 | 25,525 |
| Median construct + serialize | 11.259 ms | 1.0847 ms |
| p95 construct + serialize | 19.0135 ms | 1.3455 ms |
| Median materialize world geometry | 6.2801 ms | 6.0424 ms |
| p95 materialize world geometry | 10.4791 ms | 11.8616 ms |
| Stored geometry templates | 400 | 1 |
| World triangles | 4,800 | 4,800 |

The instanced JSON is **72.99% smaller**, and construct/serialization median was approximately 10.38× faster in this synthetic run. The world-materialization medians are close; instanced p95 was slower. It is important not to claim an unconditional speedup.

### Evidence of correctness

- Exact SHA-256 over reconstructed semantic ID, material, world vertex and face records matched.
- All 400 downward center rays returned their expected distinct IDs in both representations; six gap/outside rays missed in both.
- Material and translation edits, unique IDs, triangle counts and deterministic serialization passed.
- 10/10 focused test methods passed. See [benchmark.json](benchmark.json) and [tests.txt](tests.txt).

### Decision and next gate

Reuse a shared geometry representation where the scene contains repeated meshes and preserve per-instance semantics independently. The original expanded representation remains useful when a fully materialized result is required. This sample uses axis-aligned translated cubes and vertical rays, not arbitrary meshes, rotation, non-uniform scale, occlusion ordering or a game-engine picking system.

The measured CPU paths are JSON construction/serialization and full world-geometry materialization, not frame rate, browser loading, GPU instancing, actual network transfer or production performance. The visual is an original schematic, not a gameplay screenshot. The project is an AI-assisted clean-room engineering exhibit, with no private or merchant assets. Independent replay and real renderer integration would be separate qualification gates.
