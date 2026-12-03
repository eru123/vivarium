# Evidence Base

- **Status:** Honest mapping. This document distinguishes established results, suggestive evidence, and speculation.
- **Last updated:** 2026-12-04

## Claim-by-claim

| # | Claim | Status | Evidence |
|---|---|---|---|
| 1 | Layered control with fast reactive layers and slow deliberation is viable | **Established** | Brooks (1986, 1991); Orkin (2006); Colledanchise and Ögren (2018) |
| 2 | Homeostatic drive regulation can produce adaptive behavior without a central planner | **Established** | Ashby (1952); Cannon (1932); Keramati and Gutkin (2014) |
| 3 | Prediction error drives attention and learning | **Established** (neuroscience) | Rao and Ballard (1999); Friston (2010); Itti and Baldi (2009) |
| 4 | Habits and goal-directed control compete, with uncertainty as a switch | **Established** | Daw, Niv, and Dayan (2005); Dolan and Dayan (2013); Graybiel (2008) |
| 5 | LLMs can function as planning/reasoning modules in agent loops | **Established** (engineering) | Yao et al. (2023); Sumers et al. (2023); Wang et al. (2023) |
| 6 | LLMs are unreliable as sole controllers (latency, hallucination) | **Established** | Ji et al. (2023); general engineering experience |
| 7 | Language agents can improve from verbal feedback without weight updates | **Established** (engineering) | Shinn et al. (2023) |
| 8 | Robots can learn their body schema and environment through self-exploration | **Established** | Lungarella, Metta, Pfeifer, and Sandini (2003); Montesano, Lopes, Bernardino, and Santos-Victor (2008) |
| 9 | State estimation from noisy sensors and SLAM are mature | **Established** | Thrun, Burgard, and Fox (2005); Durrant-Whyte and Bailey (2006) |
| 10 | Multi-objective path planning is mature | **Established** | LaValle (2006) |
| 11 | Self-configuring, self-healing systems are a known pattern | **Established** | Kephart and Chess (2003) |
| 12 | A shared workspace can integrate specialists into one process | **Established** (cognitive science) | Baars (1988) |
| 13 | A soma with many heterogeneous cortexes can persist as one organism | **Speculative** | This project; no direct prior test |
| 14 | The soma can discover the world's affordances without a declared spec | **Speculative** | This project; analogy to developmental robotics and affordance learning |
| 15 | The soma can repair an incompatible cortex without human intervention | **Speculative** | This project; analogy to autonomic computing |
| 16 | The soma can explore by need and curiosity without destroying itself or its world | **Testable prediction** | This project; analogy to safe exploration and intrinsic motivation |
| 17 | The six-phase task model holds up in a desktop or server app | **Testable prediction** | This project |
| 18 | A soma without a chat cortex is still a whole organism | **Testable prediction** | This project |
| 19 | Cortex calls per unit of behavior decline with procedural learning | **Testable prediction** | This project |
| 20 | The action contract can be made robust enough for real-machine operation | **Testable prediction** | This project |

## What is established

The **ingredients** are established:

- Layered control works (Brooks).
- Homeostasis works (Ashby; Cannon).
- Prediction error is a useful signal (Rao and Ballard; Friston).
- Habit and deliberation compete (Daw, Niv, and Dayan; Dolan and Dayan).
- LLMs can plan and use tools (Yao et al.; Schick et al.).
- Language agents can learn from feedback (Shinn et al.).
- Robots can learn their body and environment through self-exploration (Lungarella et al.; Montesano et al.).
- State estimation and SLAM are mature (Thrun et al.; Durrant-Whyte and Bailey).
- Path planning is mature (LaValle).
- Self-healing systems are a known pattern (Kephart and Chess).
- A shared workspace can integrate specialists (Baars).

## What is speculative

The **composition** is speculative:

- That a soma with many heterogeneous cortexes can persist as one organism.
- That the soma can discover the world's affordances without a declared spec.
- That the soma can repair an incompatible cortex without human intervention.
- That the soma can explore safely by need and curiosity.
- That the six-phase task model holds up in a desktop or server app.
- That a soma without a chat cortex is still a whole organism.

These are engineering hypotheses. They are falsifiable, and the project is designed to test them.

## What would count as evidence

For the core claim (the soma as the living unity):

- A soma that persists across cortex swaps without losing identity or memory.
- A soma whose character is legible without a chat cortex.
- A soma that discovers a new affordance by probing.
- A soma that repairs an incompatible cortex and keeps living.
- A soma that explores safely and does not destroy itself or its world.

For the architecture:

- An action contract that survives real-world operation without unhandled exceptions.
- A trigger policy that neither spams the cortexes nor starves reflection.
- A repair loop that converges.
- A trace that makes attribution possible.

## What would count as disconfirmation

- A chat-only agent achieves the same continuity, character, and discovery with less complexity.
- The soma cannot discover the world's affordances without a declared spec.
- The soma cannot repair an incompatible cortex without human intervention.
- The soma cannot explore safely.
- The six-phase task model does not hold up in a desktop or server app.

## References

See [references.md](references.md).
