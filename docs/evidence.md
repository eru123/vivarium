# Evidence Base

**Status:** Honest mapping. This document distinguishes established results, suggestive evidence, and speculation.

## Claim-by-claim

| # | Claim | Status | Evidence |
|---|---|---|---|
| 1 | Layered control with fast reactive layers and slow deliberation is viable | **Established** | Brooks (1986, 1991); Orkin (2006); Colledanchise and Ögren (2018) |
| 2 | Homeostatic drive regulation can produce adaptive behavior without a central planner | **Established** | Ashby (1952); Keramati and Gutkin (2014) |
| 3 | Prediction error drives attention and learning | **Established** (neuroscience) | Rao and Ballard (1999); Friston (2010); Itti and Baldi (2009) |
| 4 | Habits and goal-directed control compete, with uncertainty as a switch | **Established** | Daw, Niv, and Dayan (2005); Dolan and Dayan (2013); Graybiel (2008) |
| 5 | LLMs can function as planning/reasoning modules in agent loops | **Established** (engineering) | Yao et al. (2023); Sumers et al. (2023); Wang et al. (2023) |
| 6 | LLMs are unreliable as sole controllers (latency, hallucination) | **Established** | Ji et al. (2023); general engineering experience |
| 7 | Language agents can improve from verbal feedback without weight updates | **Established** (engineering) | Shinn et al. (2023) |
| 8 | A process-owned architecture gives continuity across model swaps | **Speculative** (engineering hypothesis) | This project; no direct prior test |
| 9 | LLM-produced intentions can be compiled into procedural routines | **Speculative** | This project; analogy to skill libraries (Wang et al. 2023) |
| 10 | A creature can be "worth talking to" between LLM calls via reactive behavior | **Speculative** | This project; parasocial interaction literature (Horton and Wohl 1956) |
| 11 | Cortex calls per unit of behavior decline with procedural learning | **Testable prediction** | This project |
| 12 | The action contract can be made robust enough for real-machine operation | **Testable prediction** | This project |

## What is established

The **ingredients** are established:

- Layered control works (Brooks).
- Homeostasis works (Ashby).
- Prediction error is a useful signal (Rao and Ballard; Friston).
- Habit and deliberation compete (Daw, Niv, and Dayan; Dolan and Dayan).
- LLMs can plan and use tools (Yao et al.; Schick et al.).
- Language agents can learn from feedback (Shinn et al.).

## What is speculative

The **composition** is speculative:

- That an LLM can serve as a "cortex" over a homeostatic process.
- That the resulting creature will read as alive.
- That procedural compilation from LLM intentions is viable.
- That the action contract can be made robust enough.
- That a thin world is sufficient for character.

These are engineering hypotheses. They are falsifiable, and the project is designed to test them.

## What would count as evidence

For the core claim (process-owned continuity):

- A creature that persists across model swaps without losing identity or memory.
- A creature whose character is legible in the fast loop alone.
- A creature whose cortex-call rate declines as it learns.

For the architecture:

- An action contract that survives real-world operation without unhandled exceptions.
- A trigger policy that neither spams the cortex nor starves reflection.
- A trace that makes attribution possible.

## What would count as disconfirmation

- A model-driven loop with a persistent store achieves the same continuity and character with less complexity.
- The fast loop alone cannot produce behavior that reads as character.
- The action contract cannot be made robust.
- Procedural compilation does not reduce cortex calls.

## References

See [references.md](references.md).
