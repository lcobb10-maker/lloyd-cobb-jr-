# Strategic software vocabulary and project backlog

Original paraphrased concept index based on general knowledge of the listed books; not a full-text extraction. All projects are UNTESTED. No private architecture or credentials included.

Each project: establish baseline, candidate and hybrid under equal budgets; use held-out tests, independent verification, negative cases, measured cost and latency, and evidence readback. No production promotion without authorization.

## Wiener — Cybernetics (1948)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-001 | Feedback | queue feedback controller | overshoot and settling time |
| SSE-002 | Negative feedback | resource throttle | bounded CPU under load |
| SSE-003 | Positive feedback | runaway detector | halt amplification |
| SSE-004 | Noise | message corruption simulator | error recovery |
| SSE-005 | Communication | channel benchmark | semantic accuracy per byte |
| SSE-006 | Control | adaptive scheduler | deadline success |
| SSE-007 | Prediction | queue forecasting | held-out forecast error |
| SSE-008 | Homeostasis | resource regulator | budget violations |

## Ashby — An Introduction to Cybernetics (1956)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-009 | Requisite variety | repair repertoire selector | held-out repair coverage |
| SSE-010 | State space | lease state explorer | unreachable invalid states |
| SSE-011 | Transformation | workflow transition checker | transition correctness |
| SSE-012 | Stability | retry stability lab | bounded retries |
| SSE-013 | Equilibrium | queue balancing lab | backlog convergence |
| SSE-014 | Disturbance | fault injection lab | recovery time |
| SSE-015 | Regulation | policy controller | constraint violations |
| SSE-016 | Black box | interface inference lab | held-out behavior prediction |

## Brooks — The Mythical Man-Month (1975)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-017 | Brooks's law | team scaling experiment | delivery time at equal budget |
| SSE-018 | Communication overhead | agent topology benchmark | bytes per success |
| SSE-019 | Conceptual integrity | architecture conformance checker | contract violations |
| SSE-020 | Surgical team | specialist formation trial | verified repairs per hour |
| SSE-021 | Schedule estimation | forecast calibration | prediction error |
| SSE-022 | Second-system effect | feature scope comparison | complexity and defects |

## Weinberg — The Psychology of Computer Programming (1971)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-023 | Egoless programming | blind peer review | defect recall |
| SSE-024 | Program comprehension | agent navigation benchmark | time to correct edit |
| SSE-025 | Individual differences | specialist routing | held-out accuracy |
| SSE-026 | Group norms | review protocol experiment | regression rate |
| SSE-027 | Programming as human activity | human-agent handoff lab | intervention count |
| SSE-028 | Learning | practice transfer lab | unseen task success |

## Gamma et al. — Design Patterns (1994)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-029 | Abstract Factory | fixture family builder | compatibility |
| SSE-030 | Builder | receipt construction API | invalid states rejected |
| SSE-031 | Factory Method | runtime adapter creation | extension effort |
| SSE-032 | Prototype | scene template cloning | isolation |
| SSE-033 | Singleton | clock authority fixture | duplicate authority rejection |
| SSE-034 | Adapter | legacy MCP bridge | contract parity |
| SSE-035 | Bridge | renderer abstraction | backend parity |
| SSE-036 | Composite | scene hierarchy | traversal correctness |
| SSE-037 | Decorator | receipt instrumentation | behavior preservation |
| SSE-038 | Facade | CodeBank entrypoint | interface complexity |
| SSE-039 | Flyweight | shared mesh assets | memory savings |
| SSE-040 | Proxy | permission gateway | unauthorized calls denied |
| SSE-041 | Chain of Responsibility | repair routing | routing correctness |
| SSE-042 | Command | replayable task actions | idempotence |
| SSE-043 | Interpreter | terminal grammar | parse correctness |
| SSE-044 | Iterator | registry traversal | coverage |
| SSE-045 | Mediator | agent coordination | message overhead |
| SSE-046 | Memento | checkpoint recovery | state equality |
| SSE-047 | Observer | status subscription | delivery lag |
| SSE-048 | State | lease state machine | illegal transitions rejected |
| SSE-049 | Strategy | repair selection | held-out success |
| SSE-050 | Template Method | qualification pipeline | gate consistency |
| SSE-051 | Visitor | registry inspection | coverage |

## Fowler — Refactoring (1999)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-052 | Code smells | smell detector | precision and recall |
| SSE-053 | Extract Function | bridge decomposition | behavior parity |
| SSE-054 | Rename | domain vocabulary cleanup | comprehension time |
| SSE-055 | Move Function | dependency cleanup | coupling |
| SSE-056 | Encapsulation | lease authority API | bypass rejection |
| SSE-057 | Replace Conditional with Polymorphism | runtime routing | extension effort |
| SSE-058 | Composing methods | repair readability lab | edit accuracy |
| SSE-059 | Regression safety | refactoring harness | behavior parity |

## Evans — Domain-Driven Design (2003)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-060 | Ubiquitous language | shared dictionary validator | terminology consistency |
| SSE-061 | Bounded context | product boundary map | cross-context violations |
| SSE-062 | Entity | assignment identity model | identity preservation |
| SSE-063 | Value object | receipt digest type | invalid value rejection |
| SSE-064 | Aggregate | lease consistency boundary | atomicity |
| SSE-065 | Repository | evidence storage adapter | readback parity |
| SSE-066 | Domain service | repair policy service | rule correctness |
| SSE-067 | Context map | handoff registry | edge coverage |
| SSE-068 | Anti-corruption layer | legacy adapter | semantic parity |
| SSE-069 | Domain events | verified completion event | replay safety |

## Humble and Farley — Continuous Delivery (2010)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-070 | Deployment pipeline | qualification stages | gate bypass rejection |
| SSE-071 | Build reproducibility | repeat build lab | artifact hash parity |
| SSE-072 | Configuration management | environment manifest | drift detection |
| SSE-073 | Automated acceptance | held-out grader | false pass rate |
| SSE-074 | Artifact promotion | signed receipt gate | tamper rejection |
| SSE-075 | Rollback | isolated recovery drill | recovery time |
| SSE-076 | Continuous integration | merge test harness | regression detection |

## Ford et al. — Building Evolutionary Architectures (2017)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-077 | Fitness functions | architecture rules suite | violation detection |
| SSE-078 | Incremental change | small patch trial | regression rate |
| SSE-079 | Evolutionary architecture | adapter evolution lab | compatibility |
| SSE-080 | Coupling | dependency graph analyzer | cycle count |
| SSE-081 | Architectural dimensions | multi-objective scorecard | tradeoff visibility |
| SSE-082 | Last responsible moment | decision deferral trial | rework cost |

## Ousterhout — A Philosophy of Software Design (2018)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-083 | Strategic programming | repair versus redesign trial | future change cost |
| SSE-084 | Deep modules | simplified execution interface | caller complexity |
| SSE-085 | Information hiding | private policy implementation | dependency exposure |
| SSE-086 | Shallow modules | wrapper audit | unnecessary layers |
| SSE-087 | Temporal decomposition | workflow boundary redesign | change locality |
| SSE-088 | Pull complexity downward | adapter simplification | caller error rate |
| SSE-089 | Define errors out of existence | typed receipt API | invalid state rejection |
| SSE-090 | General-purpose modules | reusable fixture runner | reuse across tasks |
| SSE-091 | Comments and abstraction | documentation experiment | comprehension accuracy |
| SSE-092 | Consistency | interface conventions | agent edit errors |

## Skelton and Pais — Team Topologies (2019)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-093 | Stream-aligned team | product squad experiment | lead time |
| SSE-094 | Platform team | shared harness service | consumer effort |
| SSE-095 | Enabling team | agent teaching squad | skill transfer |
| SSE-096 | Complicated-subsystem team | render specialist formation | quality per compute |
| SSE-097 | Cognitive load | context budget experiment | repair accuracy |
| SSE-098 | Collaboration | paired agent trial | verified throughput |
| SSE-099 | X-as-a-service | stable MCP contract | integration effort |
| SSE-100 | Facilitating | guided learning experiment | independent success |

## Winters, Manshreck and Wright — Software Engineering at Google (2020)

| ID | Concept | Project idea | Acceptance metric |
|---|---|---|---|
| SSE-101 | Software longevity | compatibility regression suite | upgrade survival |
| SSE-102 | Scale | bounded contention benchmark | throughput and correctness |
| SSE-103 | Knowledge sharing | verified lesson retrieval | transfer accuracy |
| SSE-104 | Code review | independent review lab | defect recall |
| SSE-105 | Testing culture | mutation score dashboard | surviving mutants |
| SSE-106 | Test size | unit versus integration comparison | latency and detection |
| SSE-107 | Hermetic testing | isolated execution fixture | reproducibility |
| SSE-108 | Dependency management | dependency update trial | breakage |
| SSE-109 | Large-scale changes | bounded migration harness | regression rate |
| SSE-110 | Deprecation | interface retirement simulation | consumer compatibility |
