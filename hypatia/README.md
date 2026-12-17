<!-- nav -->
<p><a href="../README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/playa-dark.svg"><img alt="Playa" src="../nav/playa-light.svg" height="36"></picture></a><a href="../courseworld/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/courseworld-dark.svg"><img alt="Courseworld" src="../nav/courseworld-light.svg" height="36"></picture></a><a href="../alexandria/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/alexandria-dark.svg"><img alt="Alexandria" src="../nav/alexandria-light.svg" height="36"></picture></a><a href="#hypatia"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/hypatia-on-dark.svg"><img alt="Hypatia (this page)" src="../nav/hypatia-on-light.svg" height="36"></picture></a><a href="../agents/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/agents-dark.svg"><img alt="Agents" src="../nav/agents-light.svg" height="36"></picture></a><a href="../recipes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/recipes-dark.svg"><img alt="Recipes" src="../nav/recipes-light.svg" height="36"></picture></a><a href="../mouseion/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/mouseion-dark.svg"><img alt="Mouseion" src="../nav/mouseion-light.svg" height="36"></picture></a></p>
<!-- /nav -->

# Hypatia

The RAG (retrieval-augmented generation) system and local models: how a recording becomes a cited answer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../diagrams/rag-dark.svg">
  <img alt="Recordings are transcribed by Whisper, embedded and stored; a question is searched, fused, reranked and answered with citations" src="../diagrams/rag-light.svg" width="100%">
</picture>

1. **Transcribe.** Whisper produces text with word times. Lectures that already have captions use those instead.
2. **Index.** Transcripts, slides, notes and textbook pages are embedded. Each lecture passage is stored with its start and end time. Courses are searched exactly, in memory; the wiki uses Chroma.
3. **Retrieve.** Each source type is searched separately, then the lists are fused by rank, where $r_c(d)$ is the rank of passage $d$ in list $c$ and $w_c$ is the weight of that list (equal for courses):

$$\mathrm{score}(d) = \sum_{c} \frac{w_c}{60 + r_c(d)} \tag{1}$$

4. **Rerank.** A cross-encoder reads the question with each passage and keeps the best few.
5. **Answer.** The chosen LLM gets those passages and cites them.

Every answer lists what was searched and cited. Here the LLM followed up the first search with one per course:

<img src="images/searched.webp" alt="Searches in five courses and the sources cited" width="560">

Hypatia also runs the [local agents](../agents/README.md#local-agents).

## The name

Named after Hypatia of Alexandria, the mathematician and philosopher who taught in the city of the great library.
