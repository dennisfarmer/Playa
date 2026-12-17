<!-- nav -->
<p><a href="#playa"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/playa-on-dark.svg"><img alt="Playa (this page)" src="nav/playa-on-light.svg" height="36"></picture></a><a href="courseworld/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/courseworld-dark.svg"><img alt="Courseworld" src="nav/courseworld-light.svg" height="36"></picture></a><a href="alexandria/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/alexandria-dark.svg"><img alt="Alexandria" src="nav/alexandria-light.svg" height="36"></picture></a><a href="hypatia/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/hypatia-dark.svg"><img alt="Hypatia" src="nav/hypatia-light.svg" height="36"></picture></a><a href="agents/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/agents-dark.svg"><img alt="Agents" src="nav/agents-light.svg" height="36"></picture></a><a href="recipes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/recipes-dark.svg"><img alt="Recipes" src="nav/recipes-light.svg" height="36"></picture></a><a href="mouseion/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nav/mouseion-dark.svg"><img alt="Mouseion" src="nav/mouseion-light.svg" height="36"></picture></a></p>
<!-- /nav -->

# Playa

A personal dashboard that runs on one Mac: courses, media, recipes and AI agents behind a single menu. Each app is its own FastAPI service, and services start when they are opened.

The codebase is currently private. A public release is planned once it has been organized and documented.

![The XMB menu](images/xmb.webp)

| | |
|---|---|
| [**Courseworld**](courseworld/README.md) | Lecture video, slides, notes and transcript in one workspace, with an LLM pane |
| [**Alexandria**](alexandria/README.md) | Media archive: yt-dlp downloads, a leccap downloader for U-M lecture recordings, Whisper transcripts |
| [**Hypatia**](hypatia/README.md) | RAG (retrieval-augmented generation): from a recording to a cited answer |
| [**Agents**](agents/README.md) | Claude Code, Codex and Antigravity in tmux, driven by keystrokes, and local agents on MLX |
| [**Recipes**](recipes/README.md) | A Markdown cookbook with web and YouTube import |
| [**Mouseion**](mouseion/README.md) | Tasks and their dependency graph, shared by people and agents |

One question, five courses, every reference linked to its slide or moment in a lecture:

[![Notes, lecture video with transcript, and an LLM answer that cites five courses](courseworld/images/markov-chains.webp)](courseworld/README.md)

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="diagrams/architecture-dark.svg">
  <img alt="The menu talks to NEC, which starts Courseworld, Alexandria, Hypatia and Recipes and types into agents" src="diagrams/architecture-light.svg" width="100%">
</picture>

**Built with** Python, FastAPI, plain JavaScript, WebGL, MLX, Chroma, yt-dlp, FFmpeg and tmux, also Claude.

## The name

Named after the Playa Celsius I drank before an interview that went really well.

## About this repository

This repository is a preview: screenshots and diagrams only. The diagrams are [TikZ](diagrams).
