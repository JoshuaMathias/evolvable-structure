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

<!-- esoi-base: name=d93ef9d7 vision_statement=d9bf1ab6 opportunities=e04ae04d owner=e6545957 background=ba056300 solution_coherence=fd4bde44 solution_diagram=66f25aa4 implements=3360f788 -->

**Name [human]:** Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement [human]:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the value of contributions.

**Opportunities [human]:** A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

**Owner [human]:** Joshua Mathias

**Background [human]:** Joshua's exceptional expertise is framed here as evolvable structure. He's had a naturally strong desire for this and focus on it throughout his career, demonstrated by his work as an entrepreneur such as Reusability Collaboratory, Writealyze, Cantr, Spiritual Data, his approach to science and personalization, and many other things. Evolvable structure is a central point where his other skills such as recommendation systems, personalization systems, project management, translation systems, and even hypnosis and coaching come together. Consequently, his perspective is a (limited) source of truth which is informing AI how to behave. This perspective provides the intention for which the ESOI is an implementation.

**Solution coherence:** Apply the framework walks an intent owner from where they are to a sufficient specification, and puts the other five solutions to work along the way. It starts from Design the framework, which establishes the framework's design decisions in its author's own words. Apply the framework takes the owner's words through Communicate intent, which turns them into an intent specification that those who carry out the intent can act on as the owner would. It places that specification, and what is built toward it, in the structure that Ensure structure keeps, where everything built serves a solution and the next priority is clear. Apply the framework gives each solution an authoritative metric through Optimize intent, which determines the best implementation of each and so scales the value of every contribution. Apply the framework connects every dependent through Operate ESOI, which serves the selected implementation to everyone who depends on its solution, so each improvement reaches them without their doing anything. Because the next priority and the measure of better are both specified, an owner sees the whole keep progressing with little of their input.

**Solution diagram:** flowchart LR; n0["Apply the framework"]; n1["Design the framework"]; n2["Communicate intent"]; n3["Ensure structure"]; n4["Optimize intent"]; n5["Operate ESOI"]; n1 -->|"The framework's design decisions, in its author's own words"| n0; n2 -->|"An intent specification that others can act on as the owner would"| n0; n3 -->|"The network in which everything built serves a solution and the next priority is clear"| n0; n4 -->|"The best implementation of each solution, determined by its authoritative metric"| n0; n5 -->|"The selected implementation, served to all who depend on its solution"| n0

**Implements:** @life-design/enable-progress-over-time:esoi
