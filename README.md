# Llou Wyas — Engineering portfolio

**Full-stack development · AI systems · AWS Amplify · Python · JavaScript · marketing technology**

I build small, testable solutions that turn engineering requirements into working interfaces and measurable results. These three public, AI-assisted exhibits show how I approach release failures, spatial interaction and efficient data representation.

## Start here

| Project | Engineering challenge | Recorded outcome |
|---|---|---:|
| [01 · Recover the build](case-studies/compact-recovery/) | Restore an interrupted delivery without rebuilding every asset | **96.59% smaller** synthetic checkpoint · 10/10 tests |
| [02 · Path & Proof](case-studies/path-and-proof/) | Keep movement, room state, collision and UI in sync | **29/29** recorded Chrome checks |
| [03 · One Shape, Many Choices](case-studies/geometry-reuse/) | Reduce repeated data without losing identity or geometry | **72.99% smaller** synthetic JSON · 10/10 tests |

## See the work

### 01 / Release engineering

An incremental checkpoint preserves a pinned baseline and rejects corrupt or mismatched inputs before recovery. The exhibit documents both the recovery mechanism and its failure cases.

[Case study](case-studies/compact-recovery/) · [Python source](case-studies/compact-recovery/demo.py)

```bash
cd case-studies/compact-recovery
python3 demo.py
```

### 02 / Interactive systems and UI

[![Path & Proof — original schematic showing room navigation and verification](case-studies/path-and-proof/evidence.svg)](case-studies/path-and-proof/)

One shared spatial state drives the camera, collision, room membership and minimap. The final recorded browser run checks keyboard, mouse and emulated touch interactions.

[Case study](case-studies/path-and-proof/) · [HTML demo](case-studies/path-and-proof/index.html) · [JavaScript implementation](case-studies/path-and-proof/navigation.js) · [Browser receipt](case-studies/path-and-proof/browser-receipt.json)

Clone this repository and open the demo locally in a modern browser; it has no build step or external service dependency.

### 03 / Data representation and performance

[![Original geometry-reuse measurement chart](case-studies/geometry-reuse/evidence.svg)](case-studies/geometry-reuse/)

One geometry template preserves 400 distinct objects, their materials and stable IDs. The result is smaller serialized data while preserving exact reconstructed semantics.

[Case study](case-studies/geometry-reuse/) · [Python source](case-studies/geometry-reuse/demo.py) · [Benchmark](case-studies/geometry-reuse/benchmark.json) · [Test log](case-studies/geometry-reuse/tests.txt)

```bash
cd case-studies/geometry-reuse
python3 demo.py
```

## Selected product work

My work also connects engineering to customer-facing design and business operations. These are architecture and staging case summaries, not claims of public production deployment.

| Project | What I designed | Technology and status |
|---|---|---|
| **AWS Amplify — web delivery architecture** | A responsive web preview edge that presents interactive experiences while keeping business records, permissions and processing on a separate backend. | AWS Amplify, HTML/CSS, JavaScript, API contracts; architecture prepared, production deployment not claimed. |
| **Marketing & creative systems** | A customer journey that connects graphic design, a short discovery questionnaire, a visual product reveal and clear calls to request a meeting, event or sponsorship. | Responsive web design, branded collateral, consent-based analytics and customer-request workflows; design and staging work. |
| **ITT Build Lab — business automation** | A single intake workflow for meeting requests, event booking, hackathon participation and sponsor inquiries, separating preview activity from financial transactions. | Python, SQLite, JavaScript; isolated booking simulation recorded 21 passing checks. No live payments or outbound messages. |

These case summaries explain the business need, design and engineering decisions, and the verified scope. Proprietary source, customer information and internal credentials remain private.

## How to review

- **Start with a problem:** each case explains the requirement and the design decision.
- **Run the source:** the Python samples use Python 3.10+ and its standard library; the spatial sample uses HTML and JavaScript.
- **Inspect the evidence:** recorded metrics refer only to the original synthetic fixtures and measured scope. They are not production, GPU, network or physical-device performance claims.

All exhibits use original synthetic data and avoid proprietary application code and real customer data. Independent deployment and production qualification would be separate steps.
