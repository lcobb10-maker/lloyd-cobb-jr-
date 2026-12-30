# Optical Surface Inspection — recreated demonstration

**Lloyd Cobb · Data engineering / field data workflows**

This original recreation illustrates a reporting and review concept described by the portfolio owner from 2023. It is not historical software, a source-code recovery, or a reproduction of any employer's implementation. No sensitive data or actual signatures are used.

## Try it locally

Open `index.html` in a browser or serve this folder through a local static server. The demo is offline and has no external dependencies.

- Move X/Y region sliders over a 96 × 64 generated geometric pattern.
- Zoom the 12 × 12 synthetic pixel patch without smoothing.
- View the same numeric darkness values as artificial isometric elevation bars and region statistics.
- A person can inspect the displayed information; no automated decision is produced.

The geometric pattern is invented (rectangle, ring, and square). Darkness here is a synthetic 0–255 value, not a calibrated optical density or material measurement. The rendered elevation is a visualization, not inferred physical depth. A still RGB image cannot establish pen dwell time, writing pressure, three-dimensional ink depth, authenticity, or identity. Time-resolved capture and suitable independent sensors would be required for actual temporal or physical measurements.

## Test evidence

15 deterministic checks passed in an isolated JavaScript runtime, including synthetic field values, exact region statistics, invalid-region handling and a mocked document/canvas entry-point and slider update. This was **not a real-browser visual test**. Browser rendering, mobile interaction, real sensors, OCR, authentication and production deployment have not been qualified.

The demo deliberately has no upload path, signature samples, biometric matching, authenticity score, forgery or fraud classifier, private records, or network requests.

Run additional checks with Node.js: `node test.cjs`. The supplied test runner uses built-in Node modules; its underlying assertions were exercised in the isolated JavaScript runtime.
