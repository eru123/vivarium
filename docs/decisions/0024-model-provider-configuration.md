# 0024: The model provider configuration

- **ID:** 0024
- **Date:** 2026-12-04T02:30:00+08:00
- **Status:** Accepted
- **Scope:** model configuration, providers
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md)

## Context

The soma needs a model for the chat cortex. The first providers should cover most users without fragmenting the configuration.

## Decision

The first supported providers are:

- **Custom base URL, Anthropic-compatible.** The user provides a base URL and an API key. The soma uses the Anthropic Messages API.
- **OpenAI chat completions.** The user provides a base URL and an API key. The soma uses the chat completions API.
- **OpenAI responses.** The user provides a base URL and an API key. The soma uses the responses API.

Individual providers are not supported yet.

## Rationale

The custom base URL covers Anthropic and Anthropic-compatible services. The OpenAI chat completions and responses APIs cover OpenAI and OpenAI-compatible services. Individual providers can be added later without changing the configuration shape.

## Alternatives considered

- **Individual providers first.** Rejected: too many, too fragmented.
- **Local models only.** Rejected: not enough capability for the first slice.
- **No model configuration.** Rejected: the chat cortex needs a model.

## Consequences

The configuration must support provider type, base URL, API key, and model name. The API keys are secrets and must be gitignored. The soma must abstract the provider differences behind one interface.

## Implementation notes

- The configuration lives in `~/.soma-d/config/`.
- The API keys live in a separate secrets file that is gitignored.
- The soma uses the Anthropic Messages API, the OpenAI chat completions API, or the OpenAI responses API.
- Local models can work through a custom base URL if they expose a compatible API.

## Revisit when

A new provider is needed, or the abstraction leaks.

## Related decisions

[0019](0019-singleton-soma-and-vivarium-sdk.md), [0021](0021-language-split-js-sdk-python-soma.md)
