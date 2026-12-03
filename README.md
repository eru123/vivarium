# Project Vivarium

**Status:** Research through design. Installer probe; runtime not implemented yet.

> The soma is the life. The vivarium is the body. The world is the platform. The homeostat is the wisdom.

Project Vivarium is a research project on giving life to an AI by building an organism, not an agent. The soma is the life and the unity of the cortexes. The vivarium is the app that uses it. The world is the platform that shapes it. The homeostat is the self-regulating core that maintains stability, allocates the organs, repairs the soma, and explores by need and curiosity.

## Installation

macOS or Linux:

```
curl -fsSL https://raw.githubusercontent.com/eru123/vivarium/main/install.sh | bash
```

Windows (PowerShell):

```
irm https://raw.githubusercontent.com/eru123/vivarium/main/install.ps1 | iex
```

The installer downloads the release zip and a self-contained Python into `~/.soma-d`, creates the venv, installs the soma, initializes the data home as a git repo, and sets up the PATH. See [docs/installation.md](docs/installation.md).

## The architecture in one breath

The soma contains many cortexes (organs) and one homeostat. The cortexes share information through the soma and work as one organism. The vivarium is the app that provides the interface. The world is the platform that defines what is possible. The soma discovers the world's affordances, repairs incompatible cortexes, and operates in six phases: wake up, stand up, localize, orient, plan, execute.

## Documentation

**Start at [docs/index.md](docs/index.md)**: the table of contents, grouped by purpose, with reading orders for different audiences.

**The theory:** [docs/theory.md](docs/theory.md) is the central document. Start there.

**Binding rules:** [AGENTS.md](AGENTS.md): non-negotiables, updatable rules, and the amendment process.

## Repository layout

```
/
├── install.sh
├── install.ps1
├── soma/           # Python package
├── vivarium/       # JS package (vivarium SDK)
├── cortexes/       # Python cortex modules
├── docs/
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

## Naming

- **vivarium**: the app, the container, the body. It uses the soma.
- **soma**: the life, the processor, the soul. The unity of the cortexes.
- **cortex**: an organ inside the soma. Each is dedicated to a purpose. The LLM is one cortex among many.
- **world**: the platform, the environment. It defines what is possible.
- **homeostat**: the self-regulating core. It maintains stability, allocates the organs, provides muscle memory and fast judgment, and repairs the soma.

See [docs/ontology.md](docs/ontology.md) and [docs/naming.md](docs/naming.md).

## Scope

This is a research project. The installer is a probe, not a product. The runtime is not implemented yet. The documents distinguish established results from engineering hypotheses and testable predictions. See [docs/evidence.md](docs/evidence.md).

## License

Apache 2.0. See [LICENSE](LICENSE).
