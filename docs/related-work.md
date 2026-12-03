# Related Work

- **Status:** Literature review. See [references.md](references.md) for full entries.
- **Last updated:** 2026-12-04

## Subsumption and behavior-based robotics

Brooks (1986) introduced the subsumption architecture: layered control systems in which fast reactive layers never wait for slower deliberative ones. Brooks (1991) went further, arguing for "intelligence without representation": intelligence could be built from the bottom up without central models.

Vivarium inherits the layering and the principle that fast layers must not block on slow ones. It departs from Brooks in two ways: it adds many deliberative organs (the cortexes), and it makes the interface between layers an explicit, versioned contract rather than a fixed wiring.

## Intelligent agents and cognitive architectures

Wooldridge and Jennings (1995) survey the classical intelligent-agent literature, where an agent is defined by autonomy, social ability, reactivity, and proactiveness. Minsky (1986) proposed the Society of Mind: intelligence as a collection of interacting, simple agents rather than a single central mind.

Sumers et al. (2023) propose CoALA, a cognitive architecture for language agents that separates working memory, long-term memory, and action spaces. It is the closest conceptual relative: it treats the LLM as a component in a larger architecture rather than the whole agent.

Vivarium differs in making the **soma**, not the architecture diagram, the seat of continuity, and in treating the cortexes as organs of one organism rather than modules of one agent.

## Game AI

Game AI has used two-rate architectures for decades: behavior trees or utility systems tick at high frequency, while planners (GOAP, HTN) run at low frequency. Orkin's F.E.A.R. AI (2006) is a well-known example of a planner over reactive behaviors. Colledanchise and Ögren (2018) systematize behavior trees as a formalism.

Vivarium's homeostat is closer to a utility system than a behavior tree; a deliberative cortex is closer to a planner than a GOAP layer. The difference is that the "planner" is one organ among many, and the homeostat is the self-regulating core.

## LLM agents

ReAct (Yao et al. 2023) interleaves reasoning and acting, establishing the pattern of a language model that emits actions and observes results. Chain-of-thought prompting (Wei et al. 2022) showed that models can reason step by step. Toolformer (Schick et al. 2023) showed that models can learn to use external tools, which supports the action contract's typed primitives.

These systems establish that LLMs can function as deliberative components. They do not address the continuity problem: in most of them, the model is still the center of the loop, and the agent's persistence depends on the context window or an external store.

## Generative agents and memory streams

Park et al. (2023) built generative agents with a memory stream, reflection, and planning. The agents retrieve relevant memories, reflect on them, and act. This is structurally similar to Vivarium's episodic memory, semantic consolidation, and slow-loop deliberation.

The difference is embodiment and stakes: generative agents live in a simulated town; Vivarium's soma lives in a real machine with real resource constraints. The thin world is deliberate.

## Reflexion and verbal reinforcement

Shinn et al. (2023) show that language agents can improve from verbal feedback stored in memory, which the authors call "verbal reinforcement learning." This supports the idea that a cortex can learn without weight updates, which is important for the procedural layer: the model can teach routines through reflection.

## Predictive processing and active inference

Rao and Ballard (1999) and Friston (2010) frame perception and action as prediction-error minimization. Clark (2013) situates predictive processing in embodied cognition. Millidge, Seth, and Buckley (2021) review the empirical evidence. Lanillos et al. (2021) survey active inference in robotics.

Vivarium uses prediction error as a **trigger** for deliberation and repair, not as a full objective. This is a deliberate simplification: the project does not claim to implement the free-energy principle, only to borrow the idea that surprise is a useful signal for when to think.

## Homeostasis and drives

Ashby (1952) demonstrated homeostatic regulation without a central planner. Cannon (1932) named the wisdom of the body. Keramati and Gutkin (2014) integrate homeostasis with reinforcement learning. Man and Damasio (2019) argue for homeostasis in the design of feeling machines.

Vivarium's homeostat is an engineering version of these ideas: it maintains stability, allocates the cortexes, provides muscle memory and fast judgment, and repairs the soma.

## Habit and goal-directed control

Daw, Niv, and Dayan (2005) and Dolan and Dayan (2013) describe how habitual and goal-directed controllers compete, with uncertainty as a switch. Graybiel (2008) reviews the neuroscience of habits.

This is the biological basis for the procedural layer: habits are compiled routines that run without deliberation, and they are selected when the world is predictable. Vivarium's compilation/decompilation mechanism is an engineering analogue. Reinforcement learning provides the standard formalism for policies over time (Sutton and Barto 2018), though Vivarium does not assume reward maximization as its objective.

## Developmental robotics

Lungarella, Metta, Pfeifer, and Sandini (2003) survey developmental robotics: robots that learn their body schema and their environment through self-exploration. The key idea is that the agent does not start with a model of its body; it builds one through sensorimotor experience.

Vivarium's soma does the same: it does not get a spec of the world. It probes, observes errors, and builds a model of its affordances. The unknown-cortex problem is a developmental robotics problem.

## Sensor fusion and SLAM

Thrun, Burgard, and Fox (2005) present probabilistic robotics: state estimation from noisy sensors. Durrant-Whyte and Bailey (2006) survey simultaneous localization and mapping (SLAM): building a map while localizing in it.

Vivarium's task model needs both. The localize phase is a state estimation problem. If the environment is unknown, the soma builds a map while localizing. The shared state holds the estimate.

## Path planning

LaValle (2006) presents the standard algorithms for path planning: graphs, search, sampling, and optimization. The task model's plan phase is a multi-objective path planning problem: fastest or safest, long-running or shortcut, depending on circumstances.

## Options and hierarchical control

Sutton, Precup, and Singh (1999) present the options framework: temporal abstraction in reinforcement learning. An option is an initiation set, a policy, and a termination condition. The task model's six phases are options: the soma selects a phase and executes it until termination.

## Model predictive control

Rawlings, Mayne, and Diehl (2017) present model predictive control: build a model, plan over a horizon, execute the first action, observe, and replan. The task model's execute phase is an MPC loop: the soma runs the plan, monitors progress and health, and replans if something fails.

## Global workspace

Baars (1988) presents global workspace theory: a shared workspace that integrates specialist processes into one coherent process. The soma is the workspace; the cortexes are the specialists; the homeostat is the control shell.

## Autonomic computing

Kephart and Chess (2003) present the vision of autonomic computing: self-configuring, self-healing, self-optimizing, self-protecting systems. The repair loop is a biological version of this pattern: the soma detects an incompatible cortex, isolates it, replaces it, tests it, and learns.

## Affordance learning

Gibson (1979) presents affordances: what the environment offers the organism. Montesano, Lopes, Bernardino, and Santos-Victor (2008) show how a robot can learn object affordances through sensory-motor coordination.

Vivarium's discovery model is an affordance learning model: the soma probes the world and learns what it can access and use. The vivarium does not declare the affordances; the soma discovers them.

## Novelty search and open-ended evolution

Lehman and Stanley (2011) show that searching for novelty alone can produce breakthroughs that objective-driven search misses. Stanley and Lehman (2015) argue that greatness cannot be planned: open-ended search is more powerful than a fixed objective.

Vivarium's curiosity-driven exploration is an open-ended search. The soma explores the unknown because the unknown may contain capabilities that no objective would have predicted.

## Artificial life and creature design

Langton (1989) defined artificial life as the study of life-as-it-could-be. Grand (2000) built *Creatures*, a commercial game with evolving, learning creatures. These projects share Vivarium's interest in building the conditions for life rather than simulating a fixed behavior.

Vivarium's difference is the many-cortex soma, the vivarium-world layering, and the discovery-driven exploration.

## What is missing in the literature

No existing system combines:

- A portable soma with many heterogeneous cortexes.
- A vivarium that uses the soma, with the world as the platform.
- A homeostat that regulates, repairs, and explores.
- A discovery model that learns affordances without a declared spec.
- A dual-mode exploration policy with a hard safety constraint.
- A six-phase task model for a desktop or server app.

That combination is the project's contribution, if it works.

## References

See [references.md](references.md).
