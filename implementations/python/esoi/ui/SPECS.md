# Specifications of ui

**ESOI User Interface**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

## Intent

### ui

<!-- esoi-base: name=d2f9133a vision_statement=c0f86f4d opportunities=e2978158 solution_coherence=41c5f8de solution_diagram=580e6999 implements=1c678717 description=d874f969 advantages=91c90623 disadvantages=33b65949 artifacts=0dd1f4c8 uses_solution_ids=6e5a79a5 -->

**Name:** ESOI User Interface

**Vision statement:** The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.

**Opportunities:** Each intent owner could meet the framework through the entry that fits where they are now, and a wealth of solutions fitted automatically to that moment could replace one fixed path for everyone. Each integration of the framework into another system, such as Quest or AHOHS, could improve the path for every owner that system serves.

**Solution coherence:** An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any person who lacks what a topic needs, with Learn ESOI, which explains just that topic and is run only when the context-sufficiency judge says the person lacks it. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the specifications are written under. Follow application steps next relies on Write specifications, once for the problems, which say what is true today under that intent, then for the ideals, which state what opposes each critical problem, then for the solutions, which say how the problems are addressed toward the ideals. Each type needs the one before it, and what reuse finds while the solutions are written can send the work back to an earlier type, until a pass adds or changes nothing or the owner says it is done. Follow application steps then depends, for the metric, on Apply measures, which decides what best means for the solution written. Last, Follow application steps hands the planned solution over to Write the implementations, which gives it ways to compete on its metric.

**Solution diagram:** flowchart LR; A["Start where the owner is"]; B["Follow application steps"]; L["Learn ESOI"]; D["Define the intent"]; W["Write specifications"]; M["Apply measures"]; X["Write the implementations"]; L --> B; D --> B; W --> B; M --> B; X --> B

**Implements:** [apply-framework](../SPECS.md#apply-framework) (Apply the framework)

**Description:** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. Quest and AHOHS integrate ESOI as solutions in this sub-intent. Life Design and Quest creation are the interfaces to the starting point: Life Design is recommended first, after which Quest creation starts each new intention underneath the top intention it serves.

**Advantages:** Because verification and selection are automated, specifications stay consistent as the intent grows and the best implementation is used without anyone attending to it. Because AI can run the library's tools continually, progress continues with little human input. Because the library reads specifications written from the templates alone, an intent can be established before the library is taken up.

**Disadvantages:** Its automation reaches only what a program can run, which favors intents built as software. The library must be installed, and specifications kept where and how it reads them, before it returns that cost. What is automated can be trusted more than it deserves: a passing check says specifications are consistent, not that they say what the intent owner means.

**Artifacts:**
- [implementations/python/esoi/ui/apply_esoi.py::EsoiUserInterface](apply_esoi.py) | the entry that calls each other sub-intent in turn
- [implementations/python/esoi/](..) | the library, one folder per solution
- $ esoi check | verifies an intent's specifications and what is built from them
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied
- [implementations/python/esoi/ui/the_steps/](the_steps) | Application steps, the written order of the work

**Uses solution ids:**
- [design-framework](../SPECS.md#design-framework) (Design the framework)
- [communicate-intent](../SPECS.md#communicate-intent) (Communicate intent)
- [ensure-structure](../SPECS.md#ensure-structure) (Ensure structure)
- [optimize-intent](../SPECS.md#optimize-intent) (Optimize intent)
- [operate-esoi](../SPECS.md#operate-esoi) (Operate ESOI)
- [skill-distribution](../structure/skill_distribution/SPECS.md#skill-distribution) (Distribute guidance)
