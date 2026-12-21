# Intent & Interaction — repairing a UI input boundary

![Measured input regression evidence](evidence.svg)

**Original clean-room synthetic regression · actual local browser qualification**

A settings panel should modify a display, not trigger navigation. This sample deliberately reproduces an overly broad click and keyboard handler inside a fictional gallery, then compares a fixed handler that recognizes explicit route intent and stage focus.

## Try it

Open [index.html](index.html) in a modern browser. Switch between **Reproduce defect** and **Corrected behavior**. Use Change light, Show detail, click the text field, type a neutral title and apply it. Observe the route-action and panel-change counters. Explicit route buttons still work in both modes. On desktop, focus the stage and use Left/Right to change route; arrow keys inside the text input should not move the visitor in corrected mode.

[Implementation](interaction.js) · [Actual browser receipt](browser-receipt.json)

## Recorded regression comparison

| Scope | Baseline unintended route actions | Corrected unintended route actions |
|---|---:|---:|
| Desktop: 5 panel-related actions, including ArrowRight in the input | 5 | 0 |
| Mobile emulation: 4 touch actions | 4 | 0 |
| Total across matched scenarios | **9** | **0** |

The panel still recorded three functional changes in each test of each mode. The browser tests also exercised actual input editing and explicit navigation. The desktop focus test retained stage keyboard routing. The final CPU Chrome run passed **52/52 assertions**, with no runtime exceptions and no HTTP(S) page requests in the controlled page. This is a bounded comparison, not an observed production defect rate. The actual mobile typed result depended on tap caret selection, and tests checked that the exact typed value was applied rather than prescribing one text value.

## Engineering decisions

The deliberate baseline routes every click in a shared container, including events bubbling from the settings panel. It also accepts arrow keys from children. The fix admits only events targeting an explicit route control or a keyboard event when the stage itself has focus. It does not globally stop all input or suppress the panel's normal behavior. Text remains text, using textContent rather than interpreting the value as markup.

The more reliable design is to make route actions explicit rather than infer them from generic pointer activity. Real applications should also test screen readers, keyboard traversal, focus management, browser/device variation and actual scene selection independently.

## Scope

This is an AI-assisted original fixture, not real game or merchant data, proprietary code, production history or a disclosed production bug. The visual diagram above is a schematic based on the recorded browser test results, not a screenshot. Physical-phone qualification and independent review remain separate.
