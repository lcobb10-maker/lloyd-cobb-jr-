# 01 / Who gets to say yes?

A team can move quickly and still make the wrong decision. An AI workflow has the same problem, only it can repeat the mistake at machine speed.

My goal was to give distinct workers a task, let them exchange evidence, and keep the final decision outside the workers themselves. For a customer request, that means the system can prepare the next step without granting itself permission to send a message, make a payment or change a customer record.

## The design decision

**Workers propose. An independent control layer decides.** A worker receives a role-scoped task and explicit dependencies. A deterministic validator checks its output before recording a state change. A receipt ties the accepted result to its inputs.

```text
                   Customer request
                         |
           +-------------+-------------+
           |             |             |
         Intake       Consent      Availability
           +-------------+             |
                  Routing              |
                     +-----------------+
                             Review
                               |
                         Evidence audit
                               |
                       Draft confirmation
                        (not sent)
```

A missing dependency waits. Missing consent puts the request on hold. Duplicate, modified or unauthorized proposals are rejected rather than silently accepted. This keeps a human reviewer in control of consequential actions.

## Evidence

A previously recorded local orchestration rehearsal used seven distinct worker processes, SQLite and a local message transport. Its actual execution receipt reported 74 of 74 checks, including cross-role access, tampered data, duplicate events and restart behavior. A separate orchestration rehearsal recorded 62 durable events. In a separate bounded local inference evaluation, two model calls returned valid scoped drafts; neither model could authorize execution. These are local engineering measurements, not production guarantees.

The companion runnable example in this directory uses seven new scripted worker processes, a synthetic event request and a SQLite receipt chain. One run with consent reaches a draft; another run without consent remains on hold. Nine negative checks cover permission, schema, dependency and immutable history failures. The code is self-contained and does not contain proprietary source or customer information.

- [Run the Python example](demo.py): `python3 demo.py` (Python standard library).
- [Recorded example run](receipt.json): actual accepted and held outcomes.

This is evidence of orchestration and validation, not seven parallel language-model instances or financial transactions. No production release is claimed.
