# Glossary

Each term once, in plain words, and what it is not. The author's own definitions, which decide in doubt, are in [the definitions](from-the-skill.md). The second table pairs ESOI's words with the ones software people know.

## The terms

Three words are taken as given: a **person** who wants something, something that is **done or made**, and what can be **observed** afterwards. The others are built from them and from each other.

| Term | What it means | What it is not |
|---|---|---|
| **Intent** | What a person wants to be so. Written down, it is a name and a vision statement, and the folder that holds the specifications that serve it. When the two must be told apart: the *intent* is in the person, the *intent specification* is on paper and says only part of it. | A task, or a plan |
| **Problem** | What is in the way of the intent, for someone. | A missing solution ("we have no app") |
| **Ideal** | What it is like when the intent is reached, seen from one side. | A number to hit |
| **Solution** | How one or more problems can be addressed: what has to be done, what goes in and comes out, and what makes it good. Its name is a verb phrase. It says what, down to the point where two different ways could both satisfy it. | The way it is carried out. In "reach neighbours who don't read", the leaflet with pictures is one way |
| **Implementation** | One way of carrying out a solution, built already or still an idea. Its name is a noun phrase. | The only way: the present one is an implementation too |
| **Metric** | How to measure the distance between an implementation and the ideal, so that implementations can be compared. Each solution has one that decides. | The ideal itself; it can be wrong and is improved like the rest |
| **Case** | One occasion on which an implementation is tried: an input and what a good result looks like, or one real event. | |
| **Specification** (spec) | One filled-in description of any of the above. | The thing it describes |
| **Interface** | The part of a solution that others rely on: what they give and what they get. In code it is written as a function signature or a `typing.Protocol`. | The whole solution, which also says why and what is best |
| **Structure** | Which solutions there are and which relies on which. | The files and folders, which are one way to hold it |
| **Evolvable** | Said of a structure: an implementation can be replaced, and an intent can change, without effort or risk for what relies on the rest. | Changing all the time |
| **Selected** | The implementation in use now, with the reason it was chosen. | Proven best |
| **Tier** | How far a metric has been run, from an idea judged on paper (1) through free checks (2), one real case (3) and about thirty (4) to a hundred and more (5). | A grade |
| **Milestone** | A state of a solution worth reaching before the rest, with how you will know. | A date |
| **Principle** | One of the thirteen statements by which ESOI itself is designed. Thirteen is a number the author likes and no rule. | The *principle* field of an ideal, which is the value that ideal rests on |
| **Life design** | A person's own top intents, kept in a place of their choosing, which a project can serve. Optional: leave it out if you don't use one. | Something this library needs or sends anywhere |

## Beside the words software uses

| Conventional word | ESOI word | Meaning |
|---|---|---|
| Interface, contract | solution | In code, the narrow contract for one job is the solution's interface. |
| Implementation, backend, provider | arm | A concrete class that fills an interface. |
| Configured variant | `arm@option=value` | An implementation with one setting changed, scored as its own row. |
| Eval, scorer | metric | A check that gives each implementation a result on shared cases. |
| Eval results table | leaderboard | The recorded results of every implementation on every check. |
| Default, promote to default | selected, promote | The implementation a call builds when you pass nothing, set from the metric. |
| Staged evals (smoke, sample, full) | cascade, stages | Cheap evals first, costlier ones only for implementations that pass. |
| Lockfile | lock | A file (`esoi.lock.json`) that pins the defaults so production changes when you decide. |
| Dependency injection override | `provided=` | You pass your own object for an interface instead of the default. |
| Missing-configuration error | `Pending` | Raised when a call cannot run yet; the message names the key or install. |
| The project's goal | intent, top intent | The aim the whole project serves. |
| Requirement, design goal | problem, ideal | What goes wrong without a part, and what good looks like. |
| Composite component | area, composition arm | A component that calls its parts, each reached through its own interface. |
| Function, scorer or repository | kind (event, evaluate, store) | What a call returns: an output for an input (event), a score or feedback on the artifact passed in (evaluate), or a ready handle to query (store). |
| Sub-project | sub-intent | A smaller goal inside the project's goal. |
| Architecture overview kept in step with the code | solution coherence | One paragraph per project saying how its parts fit together; a check holds each stated relation to the recorded dependencies and the code. |
| Lint suppression with a reason | waiver | A recorded exception to a check, with why. |
