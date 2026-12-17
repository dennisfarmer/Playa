<!-- nav -->
<p><a href="../README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/playa-dark.svg"><img alt="Playa" src="../nav/playa-light.svg" height="36"></picture></a><a href="#courseworld"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/courseworld-on-dark.svg"><img alt="Courseworld (this page)" src="../nav/courseworld-on-light.svg" height="36"></picture></a><a href="../alexandria/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/alexandria-dark.svg"><img alt="Alexandria" src="../nav/alexandria-light.svg" height="36"></picture></a><a href="../hypatia/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/hypatia-dark.svg"><img alt="Hypatia" src="../nav/hypatia-light.svg" height="36"></picture></a><a href="../agents/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/agents-dark.svg"><img alt="Agents" src="../nav/agents-light.svg" height="36"></picture></a><a href="../recipes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/recipes-dark.svg"><img alt="Recipes" src="../nav/recipes-light.svg" height="36"></picture></a><a href="../mouseion/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/mouseion-dark.svg"><img alt="Mouseion" src="../nav/mouseion-light.svg" height="36"></picture></a></p>
<!-- /nav -->

# Courseworld

Every course in one place: recordings, slides, notes, textbooks and transcripts. Courses are grouped by semester, with a section for self learning:

![Course tiles in the Self Learning section](images/self-learning.webp)

## Lectures

The Markov chains lecture of STAT 110: notes, video with its transcript, and a question about where else Markov chains come up.

![Notes, lecture video with transcript, and an LLM answer that cites five courses](images/markov-chains.webp)

The answer links STAT 110 to PageRank in EECS 485, MCMC in DATASCI 406 and STATS 451, and Markov decision processes in EECS 445. Reference 9 leads to this moment in EECS 485:

![The PageRank lecture of EECS 485, with slides and transcript](images/pagerank.webp)

- **Video:** camera and slides are separate tiles cut from one recording. The transcript follows along, and a click on a line seeks to it.
- **Panes:** Notes, Documents, Video, Textbooks and LLM can be shown, resized and rearranged.
- **Notes:** Markdown with `[[wikilinks]]`, backlinks and KaTeX.

## LLM pane

Questions are answered from one course or any set of them. Each `[n]` opens the slide or plays the moment in the recording it came from ([how retrieval works](../hypatia/README.md)).

<img src="images/llm-models.webp" alt="The model menu" width="420">

| Provider | Models | Runs as |
|---|---|---|
| On this Mac | Qwen2.5-7B (4-bit) | MLX, fully local |
| Claude | Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 | Claude Code session |
| Codex | GPT-6-Luna, GPT-5.6-Luna | Codex session |
| Antigravity | Gemini 4 Hydrogen, four effort levels | Antigravity session |

Remote models run as hidden [agent sessions](../agents/README.md), one per chat. They can search the courses again or read a whole lecture before answering.

## Course page

![The EECS 485 course page](images/course.webp)

Recordings arrive through the [Lecture Capture pipeline](../alexandria/README.md#lecture-capture-pipeline).
