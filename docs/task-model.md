# The Task Model

- **Status:** Active theory. The six phases of how the soma operates.
- **Last updated:** 2026-12-04

## The task

The task is the unit of work: move from point A to point B, recover a service, fix a config, process a job. The soma starts from sleep or idle and ends when the task is done or abandoned.

The task model is not a thought experiment. It is the operational theory of the soma. The robot is an analogy. The real target is a desktop or server app.

## The boot sequence

The soma is woken by a vivarium call. It boots from `~/.soma-d`, listens on the local socket, and serves the connected vivariums. It loads its configuration and its data home. Then it goes through the six phases below. The phases are the boot sequence in action: wake up, stand up, localize, orient, plan, execute. When the last vivarium disconnects, the soma checks its work: if it has none, it saves and terminates; if it has work, it continues until the work is done, then saves and terminates.

## The six phases

### 1. Wake up

The soma is in a low-power state. The homeostat detects the task, wakes the soma, and allocates cortexes.

### 2. Stand up

The soma initializes its cortexes and checks their health. It establishes a stable baseline. If a cortex is missing or incompatible, it discovers or creates a replacement.

In the robot analogy: the wheels and the balance sensor work together to self-right.

In the desktop or server app: the log reader, the process watcher, the file writer, and the network probe start and check their health.

### 3. Localize

The soma discovers its state: where it is, what it has, what its resources are, what its budget is.

In the robot analogy: wheel odometry, the IMU, vision, LiDAR.

In the desktop or server app: files, processes, resources, network position.

### 4. Orient

The soma discovers what it can access: permissions, tools, APIs, services. It builds a map of the environment.

In the robot analogy: left and right, landmarks, the path.

In the desktop or server app: permissions, tools, APIs, services.

### 5. Plan

The soma chooses a strategy: fastest or safest, long-running or shortcut, depending on circumstances.

In the robot analogy: the fastest path or the safest path.

In the desktop or server app: restart now, back up and restart, or fail over.

### 6. Execute

The soma runs the task, monitors progress and health, and replans if something fails.

In the robot analogy: follow the path, keep balance, avoid obstacles.

In the desktop or server app: restart the service, watch the health checks, verify the fix.

## The architecture for the task

- **Shared state.** The task, the pose, the map, the plan, and the sensor readings.
- **Cortex set.** The organs needed for each phase.
- **Homeostat.** Allocates cortexes, detects failures, triggers repair.
- **Task graph.** The phases and their transitions.
- **Replanning.** The world changes; the soma adapts.

The closest pattern is a blackboard or global workspace: the soma is the shared workspace, the cortexes are the specialists, and the homeostat is the control shell (Baars, 1988).

## The hard parts

- **Unknown cortexes.** The soma does not know in advance which cortexes it has or needs. It discovers them.
- **Shared information.** The cortexes need a common state.
- **Coordination.** The cortexes must agree on a goal and a timing.
- **Safety.** The soma must not destroy itself or its world.
- **Planning under uncertainty.** The world changes; the soma must replan.

## The research it connects to

- **Developmental robotics.** Robots learn their body and environment through self-exploration (Lungarella, Metta, Pfeifer, & Sandini, 2003).
- **Sensor fusion and SLAM.** Combining odometry, IMU, and vision into a coherent state estimate (Thrun, Burgard, & Fox, 2005; Durrant-Whyte & Bailey, 2006).
- **Path planning.** Multi-objective planning over time, safety, and energy (LaValle, 2006).
- **Options and hierarchical reinforcement learning.** Each phase is an option (Sutton, Precup, & Singh, 1999).
- **Model predictive control.** Plan, execute, monitor, replan (Rawlings, Mayne, & Diehl, 2017).
- **Global workspace.** The shared state that integrates specialists into one organism (Baars, 1988).

## References

See [references.md](references.md).
