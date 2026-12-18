# Specifications of esoi

**Evolvable Structure that Optimizes Intent (ESOI)**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md)

**Sub-intents**:
- [optimization](../implementations/python/esoi/optimization/SPECS.md#optimization) (Pragmatic Optimization)
- [runtime](../implementations/python/esoi/runtime/SPECS.md#runtime) (ESOI Runtime)
- [standards](../implementations/python/esoi/standards/SPECS.md#standards) (ESOI Standards)
- [structure](../implementations/python/esoi/structure/SPECS.md#structure) (Structure Tools)
- [ui](../implementations/python/esoi/ui/SPECS.md#ui) (ESOI User Interface)
- [understanding](../implementations/python/esoi/understanding/SPECS.md#understanding) (Pragmatic Understanding)

## Intent

### esoi

<!-- esoi-base: name=d93ef9d7 vision_statement=d9bf1ab6 opportunities=e04ae04d owner=e6545957 background=ba056300 solution_coherence=9c388aa5 solution_diagram=2c8ff233 implements=3360f788 -->

**Name [human]:** Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement [human]:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the value of contributions.

**Opportunities [human]:** A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

**Owner [human]:** Joshua Mathias

**Background [human]:** Joshua's exceptional expertise is framed here as evolvable structure. He's had a naturally strong desire for this and focus on it throughout his career, demonstrated by his work as an entrepreneur such as Reusability Collaboratory, Writealyze, Cantr, Spiritual Data, his approach to science and personalization, and many other things. Evolvable structure is a central point where his other skills such as recommendation systems, personalization systems, project management, translation systems, and even hypnosis and coaching come together. Consequently, his perspective is a (limited) source of truth which is informing AI how to behave. This perspective provides the intention for which the ESOI is an implementation.

**Solution coherence:** Apply the framework establishes the framework as the root structure of an intent by putting each of the other five solutions in place, after which they work with each other directly. It starts from the framework's design decisions, which Design the framework establishes in its author's own words, and from the intent in its owner's words, which Communicate intent turns into an intent specification that others can act on as the owner would. It places that specification, and what is built toward it, in the network of Ensure structure, where everything implemented has a purpose and the next priority is clear. It gives each solution an authoritative metric through Optimize intent, which determines the best implementation of each and so raises the value of every contribution. It connects those who depend on each solution through Operate ESOI, which puts the selected implementation to use for all of them and so extends the reach of every contribution. Understanding writes, finds and corrects specifications in the network that structure holds, has its own ways of specifying compared by optimization, and receives the best of them through operation. Structure is kept readable and correctable for people by understanding, checks that each metric's tiers and results agree with their solutions before optimization acts on them, and through operation both verifies each selection and receives the best implementation of its own solutions. Optimization reads each solution, its implementations and its metric from structure, measures every alternative as operation would serve it, and finds through understanding the specifications that a piece of work concerns. Operation reads each solution's selection from structure and relies on optimization to confirm, on a dependent's own metric, that a newly selected implementation serves that dependent. An intention that is understood and held in a root structure is operationalized, and the impact of each contribution scales as its value rises and it reaches all who depend on it; because the next priority and the measure of better are both specified, an intent owner sees the whole continue to progress with little of their input.

**Solution diagram:** flowchart LR; A["Apply the framework"]; U["Communicate intent"]; S["Ensure structure"]; O["Optimize intent"]; R["Operate ESOI"]; D["Design the framework"]; D -->|"The framework's design decisions, in its author's own words"| A; U -->|"An intent specification that others can act on as the owner would"| A; S -->|"The network in which everything implemented has a purpose and the next priority is clear"| A; O -->|"The best implementation of each solution, determined by its authoritative metric"| A; R -->|"The selected implementation, put to use for all who depend on its solution"| A; S -->|"The network in which specifications are written, found and corrected"| U; O -->|"The comparison of understanding's own ways of specifying"| U; R -->|"The best implementation of each of understanding's own solutions"| U; U -->|"The readable form of the network, and the corrections people make to it"| S; O -->|"Each metric's tiers and results, to be verified"| S; R -->|"Each selection, to be verified, and the best implementation of each of structure's own solutions"| S; S -->|"Each solution, its implementations and its metric"| O; R -->|"Each alternative, served as it would be used, to be measured"| O; U -->|"The specifications that a piece of work concerns"| O; S -->|"Each solution's selection"| R; O -->|"Verification of a newly selected implementation on a dependent's own metric"| R

**Implements:** @life-design/enable-progress-over-time:esoi
