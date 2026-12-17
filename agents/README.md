<!-- nav -->
<p><a href="../README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/playa-dark.svg"><img alt="Playa" src="../nav/playa-light.svg" height="36"></picture></a><a href="../courseworld/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/courseworld-dark.svg"><img alt="Courseworld" src="../nav/courseworld-light.svg" height="36"></picture></a><a href="../alexandria/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/alexandria-dark.svg"><img alt="Alexandria" src="../nav/alexandria-light.svg" height="36"></picture></a><a href="../hypatia/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/hypatia-dark.svg"><img alt="Hypatia" src="../nav/hypatia-light.svg" height="36"></picture></a><a href="#agents"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/agents-on-dark.svg"><img alt="Agents (this page)" src="../nav/agents-on-light.svg" height="36"></picture></a><a href="../recipes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/recipes-dark.svg"><img alt="Recipes" src="../nav/recipes-light.svg" height="36"></picture></a><a href="../mouseion/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/mouseion-dark.svg"><img alt="Mouseion" src="../nav/mouseion-light.svg" height="36"></picture></a></p>
<!-- /nav -->

# Agents

Playa has two kinds of agents: coding agents in terminals, and [local agents](#local-agents) on the Mac itself.

## Terminal agents

Coding agents run as ordinary terminal programs. Each job is its own tmux session, and messages are typed into it as keystrokes.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../diagrams/agents-dark.svg">
  <img alt="NEC pastes messages into tmux sessions and receives reports over MCP" src="../diagrams/agents-light.svg" width="100%">
</picture>

```sh
tmux -L playa-agents load-buffer -b msg -              # the message, from stdin
tmux -L playa-agents paste-buffer -p -d -b msg -t job  # bracketed paste
tmux -L playa-agents send-keys -t job Enter
```

- **Any CLI works the same way.** Claude Code, Codex and Antigravity share one layer for input, attach and interrupt.
- **Jobs outlive the browser.** Closing a tab only detaches it, and any session can be reopened and typed into.
- **Keystrokes in, reports out.** Agents answer through an MCP tool, `agent_report`, with progress, questions and one final result. No screen scraping for results.
- **Agents can start agents.** An orchestrator splits work into [tasks](../mouseion/README.md), picks a model tier for each one and answers its workers' questions.

![The Agents menu](images/xmb-agents.webp)

The [LLM pane](../courseworld/README.md#llm-pane) in Courseworld uses the same sessions for its remote models.

## Local agents

[Hypatia](../hypatia/README.md) runs its own agents on MLX, with no cloud model involved.

| Agent | Model | Job |
|---|---|---|
| Chat | Qwen2.5-7B (4-bit) | Answers from retrieved passages, with citations |
| Reasoning | Qwen2.5-7B (4-bit) | Edits wiki pages in a tool loop: one action, one observation, repeat |
| Lint | Qwen2.5-7B (4-bit) | Reads related pages together and reports contradictions, overlap and missing links |
| Indexer | Llama-3.2-3B (4-bit) | Summarizes and tags each new source before it is embedded |

Models load on first use, take turns in memory and unload when idle, so everything fits on an 18 GB Mac.
