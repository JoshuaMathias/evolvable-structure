# risk_tags

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > risk_tags

Part of [Pragmatic Understanding](../README.md)

## [Find the risk tags](README.md) ([`find-risk-tags`](SPECS.md#find-risk-tags))

**Purpose:** Name every known risk that a solution or a change is exposed to, without its author having to think of it.

**Approach:** Read the tags stated on the solution, on what it specializes and on the approaches its implementation applies, and add each tag whose condition a file or a word in it meets, naming what shows it.

**Application question:** Which circumstances of this job bring a risk that its kind does not already say?

**Out of scope:** What a tag brings about, which Apply the risk tags does. Saying what kind of solution it is, which specializing does. Finding similar or connected solutions, which search and the links between specifications do.

- **Problems:**
  - **[Known risk met unaware](SPECS.md#prob-known-risk-met-unaware):** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.
  - **[Structure rules decay](../../structure/structure_check/SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- **Ideals:**
  - **[Prepared for known risks](SPECS.md#ideal-known-risk-met-prepared):** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.
  - **[Structural integrity](../../structure/structure_check/SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Stated Tags and Conditions](SPECS.md#find-risk-tagsstated_and_conditions):** The tags written on the specification, those of the general solutions it specializes, and each tag whose condition is met: a pattern the path of a file matches, or a word in the text being written. The conditions are written once, in the tag's row.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-find-the-risk-tags):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: solutions and files, each with the tags it is exposed to; some state a tag, some inherit it, some show it in a file and some only look as if they do. Pass rule: a case passes when exactly the expected tags are found, each with what shows it. Ensures: Ensures that a known risk is named for an author who does not know the tag. Limits: The examples are written by hand, so they show that the implementation does what it says and not how often a real risk is found.
- Implemented by: [`implementations/python/esoi/understanding/risk_tags/apply_tags.py`](apply_tags.py), [`implementations/python/esoi/understanding/risk_tags/find_tags.py`](find_tags.py), [`implementations/python/esoi/understanding/risk_tags/interface.py`](interface.py), [`implementations/python/esoi/understanding/risk_tags/report.py`](report.py), [`implementations/python/evaluation/components/find_risk_tags/__init__.py`](../../../evaluation/components/find_risk_tags/__init__.py), [`implementations/python/evaluation/components/find_risk_tags/broken/__init__.py`](../../../evaluation/components/find_risk_tags/broken/__init__.py), [`implementations/python/evaluation/components/find_risk_tags/broken/every_tag.py`](../../../evaluation/components/find_risk_tags/broken/every_tag.py), [`implementations/python/evaluation/components/find_risk_tags/cases.json`](../../../evaluation/components/find_risk_tags/cases.json) and 5 more

### Top implementations of Find the risk tags

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Stated Tags and Conditions (`stated_and_conditions`) | 100% (11 of 11 cases) | free | selected |
| 2 | Stated Tags (`stated_only`) | 45% (5 of 11 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-find-the-risk-tags)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Apply the risk tags](README.md) ([`apply-risk-tags`](SPECS.md#apply-risk-tags))

**Purpose:** Bring what is known about a risk to whoever works on a solution exposed to it, at the moment it matters.

**Approach:** Collect the rules, settings and measures that the tags of a solution call for, each with the tag and what showed it.

**Application question:** What has to be done differently because of this risk?

**Out of scope:** Deciding which tags apply, which Find the risk tags does. Judging whether a rule was held, which the measuring solutions do.

- **Problems:**
  - **[Known risk met unaware](SPECS.md#prob-known-risk-met-unaware):** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.
  - **[Structure rules decay](../../structure/structure_check/SPECS.md#prob-structure-rules-decay):** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- **Ideals:**
  - **[Prepared for known risks](SPECS.md#ideal-known-risk-met-prepared):** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.
  - **[Structural integrity](../../structure/structure_check/SPECS.md#ideal-structural-integrity):** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** `esoi check`
- **Selected implementation:** **[Tag Table](SPECS.md#apply-risk-tagsfrom_the_tag_table):** The rules are the standards that have the tag. The settings and the solutions that judge the work are in the tag's row.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-the-risk-tags):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: sets of found tags, a tag table and standards, each with what has to follow. Pass rule: a case passes when nothing is missing and nothing is added. Ensures: Ensures that what is known about a risk reaches the work exposed to it. Limits: Whether the author then follows the rule is outside it.
- Implemented by: [`implementations/python/esoi/understanding/risk_tags/apply_tags.py`](apply_tags.py), [`implementations/python/esoi/understanding/risk_tags/find_tags.py`](find_tags.py), [`implementations/python/esoi/understanding/risk_tags/interface.py`](interface.py), [`implementations/python/esoi/understanding/risk_tags/report.py`](report.py), [`implementations/python/esoi/structure/structure_check/rules/tag_rules.py`](../../structure/structure_check/rules/tag_rules.py), [`implementations/python/evaluation/components/apply_risk_tags/__init__.py`](../../../evaluation/components/apply_risk_tags/__init__.py), [`implementations/python/evaluation/components/apply_risk_tags/broken/__init__.py`](../../../evaluation/components/apply_risk_tags/broken/__init__.py), [`implementations/python/evaluation/components/apply_risk_tags/broken/brings_nothing.py`](../../../evaluation/components/apply_risk_tags/broken/brings_nothing.py) and 5 more

### Top implementations of Apply the risk tags

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Tag Table (`from_the_tag_table`) | 100% (6 of 6 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-apply-the-risk-tags)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Stated Tags](SPECS.md#find-risk-tagsstated_only)** | `find-risk-tags:stated_only` | The tags written on the solution's own specification. | [`interface.py`](interface.py) |  | none |
| **[Stated Tags and Conditions](SPECS.md#find-risk-tagsstated_and_conditions)** | `find-risk-tags:stated_and_conditions` | The tags written on the specification, those of the general solutions it specializes, and each tag whose condition is met: a pattern the path of a file matches, or a word in the text being written. The conditions are written once, in the tag's row. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Tag Table](SPECS.md#apply-risk-tagsfrom_the_tag_table)** | `apply-risk-tags:from_the_tag_table` | The rules are the standards that have the tag. The settings and the solutions that judge the work are in the tag's row. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-find-the-risk-tags):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `stated_and_conditions`, 11 of 11 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-apply-the-risk-tags):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `from_the_tag_table`, 6 of 6 cases)

## Problems

- **[Known risk met unaware](SPECS.md#prob-known-risk-met-unaware):** Someone works on something that carries a known risk without knowing that it does, or without knowing what has already been learned about that risk, so a known mistake is made again.

## Ideals

- **[Prepared for known risks](SPECS.md#ideal-known-risk-met-prepared):** What one person learns from a mistake protects everyone who comes after, when it reaches them at the moment the same risk is present, and only then.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
