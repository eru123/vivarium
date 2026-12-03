# Related Work

**Status:** Literature review. See [references.md](references.md) for full entries.

## Subsumption and behavior-based robotics

Brooks (1986) introduced the subsumption architecture: layered control systems in which fast reactive layers never wait for slower deliberative ones. Brooks (1991) went further, arguing for "intelligence without representation": intelligence could be built from the bottom up without central models.

Vivarium inherits the layering and the principle that fast layers must not block on slow ones. It departs from Brooks in two ways: it adds a deliberative organ (the LLM), and it makes the interface between layers an explicit, versioned contract rather than a fixed wiring.

## Intelligent agents and cognitive architectures

Wooldridge and Jennings (1995) survey the classical intelligent-agent literature, where an agent is defined by autonomy, social ability, reactivity, and proactiveness. Minsky (1986) proposed the Society of Mind: intelligence as a collection of interacting, simple agents rather than a single central mind.

Sumers et al. (2023) propose CoALA, a cognitive architecture for language agents that separates working memory, long-term memory, and action spaces. It is the closest conceptual relative: it treats the LLM as a component in a larger architecture rather than the whole agent.

Vivarium differs in making the **process**, not the architecture diagram, the seat of continuity, and in making the fast loop a first-class character rather than a thin executor.

## Game AI

Game AI has used two-rate architectures for decades: behavior trees or utility systems tick at high frequency, while planners (GOAP, HTN) run at low frequency. Orkin's F.E.A.R. AI (2006) is a well-known example of a planner over reactive behaviors. Colledanchise and Ögren (2018) systematize behavior trees as a formalism.

Vivarium's fast loop is closer to a utility system than a behavior tree; the slow loop is closer to a planner than a GOAP layer. The difference is that the "planner" is a language model, which brings latency, cost, and reliability problems that game AI never had to solve.

## LLM agents

ReAct (Yao et al. 2023) interleaves reasoning and acting, establishing the pattern of a language model that emits actions and observes results. Chain-of-thought prompting (Wei et al. 2022) showed that models can reason step by step, which is what makes the slow loop's deliberation possible. Toolformer (Schick et al. 2023) showed that models can learn to use external tools, which supports the action-contract's typed primitives.

These systems establish that LLMs can function as deliberative components. They do not address the continuity problem: in most of them, the model is still the center of the loop, and the agent's persistence depends on the context window or an external store.

## Generative agents and memory streams

Park et al. (2023) built generative agents with a memory stream, reflection, and planning. The agents retrieve relevant memories, reflect on them, and act. This is structurally similar to Vivarium's episodic memory, semantic consolidation, and slow-loop deliberation.

The difference is embodiment and stakes: generative agents live in a simulated town; Vivarium's creature lives on a real machine with real resource constraints. The thin world is deliberate.

## Reflexion and verbal reinforcement

Shinn et al. (2023) show that language agents can improve from verbal feedback stored in memory, which the authors call "verbal reinforcement learning." This supports the idea that the cortex can learn without weight updates, which is important for the procedural layer: the model can teach routines through reflection.

## Predictive processing and active inference

Rao and Ballard (1999) and Friston (2010) frame perception and action as prediction-error minimization. Clark (2013) situates predictive processing in embodied cognition. Millidge, Seth, and Buckley (2021) review the empirical evidence. Lanillos et al. (2021) survey active inference in robotics.

Vivarium uses prediction error as a **trigger** for deliberation, not as a full objective. This is a deliberate simplification: the project does not claim to implement the free-energy principle, only to borrow the idea that surprise is a useful signal for when to think.

## Homeostasis and drives

Ashby (1952) demonstrated homeostatic regulation without a central planner. Keramati and Gutkin (2014) integrate homeostasis with reinforcement learning. Man and Damasio (2019) argue for homeostasis in the design of feeling machines.

Vivarium's homeostat is an engineering version of these ideas: drives are variables with bounds, and behavior is the maintenance of those bounds.

## Habit and goal-directed control

Daw, Niv, and Dayan (2005) and Dolan and Dayan (2013) describe how habitual and goal-directed controllers compete, with uncertainty as a switch. Graybiel (2008) reviews the neuroscience of habits.

This is the biological basis for the procedural layer: habits are compiled routines that run without deliberation, and they are selected when the world is predictable. Vivarium's compilation/decompilation mechanism is an engineering analogue. Reinforcement learning provides the standard formalism for policies over time (Sutton and Barto 2018), though Vivarium does not assume reward maximization as its objective.

## Artificial life and creature design

Langton (1989) defined artificial life as the study of life-as-it-could-be. Grand (2000) built *Creatures*, a commercial game with evolving, learning creatures. These projects share Vivarium's interest in building the conditions for life rather than simulating a fixed behavior.

Vivarium's difference is the LLM as a deliberative organ (something ALife did not have) and the real-machine embodiment.

## What is missing in the literature

No existing system combines:

- A homeostatic fast loop with real resource stakes.
- An LLM as a swappable deliberative organ.
- An explicit, versioned action contract.
- Procedural compilation from deliberate intentions.
- A real-machine embodiment with a human relationship channel.

That combination is the project's contribution, if it works.

## References

See [references.md](references.md).
