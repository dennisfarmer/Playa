<!-- nav -->
<p><a href="../README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/playa-dark.svg"><img alt="Playa" src="../nav/playa-light.svg" height="36"></picture></a><a href="../courseworld/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/courseworld-dark.svg"><img alt="Courseworld" src="../nav/courseworld-light.svg" height="36"></picture></a><a href="../alexandria/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/alexandria-dark.svg"><img alt="Alexandria" src="../nav/alexandria-light.svg" height="36"></picture></a><a href="../hypatia/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/hypatia-dark.svg"><img alt="Hypatia" src="../nav/hypatia-light.svg" height="36"></picture></a><a href="../agents/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/agents-dark.svg"><img alt="Agents" src="../nav/agents-light.svg" height="36"></picture></a><a href="../recipes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/recipes-dark.svg"><img alt="Recipes" src="../nav/recipes-light.svg" height="36"></picture></a><a href="#mouseion"><picture><source media="(prefers-color-scheme: dark)" srcset="../nav/mouseion-on-dark.svg"><img alt="Mouseion (this page)" src="../nav/mouseion-on-light.svg" height="36"></picture></a></p>
<!-- /nav -->

# Mouseion

Where Playa is planned and documented. Every change to Playa starts as a task: a Markdown file that people and [agents](../agents/README.md) both read and write.

![Mouseion in the XMB menu](images/xmb-mouseion.webp)

## Task types

| Type | For | In the graph |
|---|---|---|
| **Standard** | Anything with several steps, services or sessions: goal, context, plan, progress log, verification, outcome | Yes |
| **Simple** | One small change: goal, context, progress log, outcome | No |
| **Curation** | Work done *in* Playa rather than *on* it, such as entering recipes. Kept in its own collection | If standard |

## Dependency graph

A standard task names the tasks it depends on, which makes the whole set a directed acyclic graph.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../diagrams/mouseion-dark.svg">
  <img alt="Tasks move from backlog to active to done, and wait on the tasks they depend on" src="../diagrams/mouseion-light.svg" width="100%">
</picture>

- **Ready:** a task is ready when everything it depends on is done. Above, speaker labels wait for the transcription queue.
- **In parallel:** two tasks can run at once if neither depends on the other and they change different services. LectureRecap and the transcription queue are independent, but both change Alexandria, so they take turns.
- **Checked:** a validator rejects cycles, missing tasks and files in the wrong folder.

An [orchestrator agent](../agents/README.md) reads this graph to decide which tasks its workers can start.

## Example task

LectureRecap answers a question about a course with clips from its lectures. It needed word-level timestamps first, so it depends on timed transcripts:

```yaml
id: lecture-recap
type: standard
status: done
depends_on: [timed-transcripts, rename-sage-hypatia]
primary: [alexandria]                          # changed and owned by this task
secondary: [hypatia, courseworld, frontend]    # touched lightly
```

The same file in Mouseion:

![The LectureRecap task, with its services, dependencies and checklist](images/task.webp)

## The name

Named after the Mouseion of Alexandria, a research campus and "shrine of the muses" that gave rise to the word museum. The library that gave [Alexandria](../alexandria/README.md) its name was part of it.
