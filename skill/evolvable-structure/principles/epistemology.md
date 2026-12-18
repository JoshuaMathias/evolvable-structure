# Epistemology: how ESOI decides what is true or best

Read when you judge evidence, choose between alternatives, rate anything, or write an intent's Background field.

ESOI is its author's epistemology applied to design. Its home is the Background of the Measurement quality intent (the
root intent for metrics, in the ESOI repository under `optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/`), in Joshua's own
words from his dissertation proposal: objectivity is relative and contextual, and three values (as much data as reasonably
possible, a quantitative approach to compare alternatives, alternative perspectives) decide how truth is judged; his own
bias is named and offset by method. Read it there; this page says where ESOI carries each value.

## Where each value lives in ESOI

| Value | What it asks of you | Where ESOI carries it |
|---|---|---|
| As much data as reasonably possible | Judge on every case and source you can reach at reasonable cost, not on the ones at hand | Metrics on cases that mix the kinds that occur in reality (`metrics.md`); public evidence researched before your own runs (`principles/research.md`, research standard); knowledge recorded per solution so it accumulates |
| Compare alternatives quantitatively | Never pick by impression when alternatives can be measured; state how sure the comparison is | Principle 4 (selection by the authoritative metric), cascading conditionals, measurement quality and likelihood calibration (results as probabilities with uncertainty) |
| Alternative perspectives | Seek the perspectives that would disagree, and let them be measured, not argued away | Principle 7 (perspectives are implementations), alternative exploration in the optimization intent, blind raters, a person's correction overriding an AI's |
| Objectivity is relative and contextual | A result is objective for a stated context: its cases, its raters, its intent | Each metric's limits line; ratings stating their scale, rater and whether blind; parent intent perspectives overriding a child's |

## Positionality in an intent's Background

The template's Background field asks what about the intent's creator or owner could inform how the intent is specified.
Write the owner's positionality there: the values and experience that shape how they judge what is true or best, and the
bias these may bring. Then name, in the metrics or alternatives, what offsets that bias. An owner's position informs the
specification; it does not exempt it from measurement.
