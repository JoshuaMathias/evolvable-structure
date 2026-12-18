# Roots

This page is generated from `esoi/roots.csv` and the specifications by `esoi check --write-docs`. Edit `esoi/roots.csv` and the specifications, not this page.

## What a root is

A root is the first of a type: the first specification, the first metric, the first philosophy, the one every later instance of that type builds from (the author, 2026-12-18: root is the first of it). Root applies both to what builds the initial structure and to what is used as the system runs, so a type can have a creating root and an applying root. Every root is a solution specification. Root is a property shown here, never part of a solution's name or id.

## How it is determined

From dependencies. Each type below says what makes a solution its root. The page names the solution that meets it, for creating and for applying, and shows each one's purpose beside it. Where no solution or more than one qualifies, the page says so, and that is a gap to fix.

## Types, in order of first dependencies

Each type applies the one before it, and every one is measured.

### 1. Philosophy

Applies: the author's background.
What makes a solution its root: what every judgement in the framework traces to.

- **Creating root**: [Interpret philosophy](../implementations/python/esoi/standards/interpret_philosophy/SPECS.md#interpret-philosophy) (`interpret-philosophy`): Let anyone judge as a philosophy would, without its holder.
- **Applying root**: [Apply philosophy](../implementations/python/esoi/standards/apply_philosophy/SPECS.md#apply-philosophy) (`apply-philosophy`): Give every decision in the framework a judgement traced to its philosophy.

### 2. Assumptions

Applies: philosophy.
What makes a solution its root: what every derived assumption traces to.

- **Creating root**: [Design the framework](../implementations/python/esoi/SPECS.md#design-framework) (`design-framework`): Establish what the design framework is.
- **Applying root**: [Apply philosophy](../implementations/python/esoi/standards/apply_philosophy/SPECS.md#apply-philosophy) (`apply-philosophy`): Give every decision in the framework a judgement traced to its philosophy.
- Design the framework creates them because its output holds them in the author's words.

### 3. Quality standard

Applies: assumptions.
What makes a solution its root: the scale every rating uses.

- **Creating root**: [Define rating scales](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (`rating-scales`): Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.
- **Applying root**: [Measure content representation](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/SPECS.md#content-representation) (`content-representation`): Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

### 4. Instruction

Applies: quality standard.
What makes a solution its root: the instruction no other overrides.

- **Creating root**: [Instruct as the author](../implementations/python/esoi/standards/instruct_as_author/SPECS.md#instruct-as-author) (`instruct-as-author`): Give everyone who applies the framework the author's own direction, which no other instruction overrides.
- **Applying root**: [Convey framework guidance](../implementations/python/esoi/standards/the_standard/SPECS.md#the-standard) (`the-standard`): Enable anyone to apply ESOI without its author.
- Instruct as the author is in ESOI Standards. Design the framework produces SKILL.md through it.

### 5. Structure

Applies: instruction.
What makes a solution its root: the template every intent is shaped by.

- **Creating root**: [Follow the specification template](../implementations/python/esoi/structure/intent_registry/template_sync/SPECS.md#template-sync) (`template-sync`): Keep every specification true to the specification templates as their author refines them.
- **Applying root**: [Hold intent specifications](../implementations/python/esoi/structure/intent_registry/SPECS.md#intent-registry) (`intent-registry`): Hold an intent's specifications as one source of truth for all who work on it.

### 6. Specification

Applies: structure.
What makes a solution its root: what every spec in ESOI's format is written or found through.

- **Creating root**: [Write specifications](../implementations/python/esoi/understanding/specification_writing/SPECS.md#specification-writing) (`specification-writing`): Represent the intent owner's meaning exactly in every specification.
- **Applying root**: [Search specifications](../implementations/python/esoi/understanding/spec_search/SPECS.md#spec-search) (`spec-search`): Bring each reader the specifications that bear on their task.
- Specification writing is in Pragmatic Understanding. The solution above ESOI produces ESOI's top intent by applying it.

### 7. Metric

Applies: specification.
What makes a solution its root: what every metric is created and run through.

- **Creating root**: [Apply a measure across intents](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/metric_application/SPECS.md#metric-application) (`metric-application`): Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.
- **Applying root**: [Compare implementations by metric](../implementations/python/esoi/optimization/leaderboard/SPECS.md#leaderboard) (`leaderboard`): Determine the best implementation of each solution by its metric.
- Cascading comparison (`leaderboard`) runs each tier through Real measurement (`measurement-harness`).

### 8. System

Applies: metric.
What makes a solution its root: what every call goes through.

- **Creating root**: [Assemble systems by interface](../implementations/python/esoi/runtime/assemble_by_name/SPECS.md#assemble-by-name) (`assemble-by-name`): Compose any system from parts that depend only on each other's interfaces.
- **Applying root**: [Select implementations by context](../implementations/python/esoi/runtime/implementation_selection/SPECS.md#implementation-selection) (`implementation-selection`): Serve every use of a solution with the implementation decided as best for its context.

### 9. Starting point

Applies: system.
What makes a solution its root: where every intent owner enters.

- **Creating root**: gap, no solution qualifies yet.
- **Applying root**: [Start where the owner is](../implementations/python/esoi/ui/start_where_owner_is/SPECS.md#start-where-owner-is) (`start-where-owner-is`): Give every intent owner the best entry into the framework for where they are now.

## Gaps

- Starting point, creating root: none yet
