# A cascading conditional's fields

A metric's `cascading_conditionals` is an ordered list of stages, cheapest first (see [choosing by metric](../explanation/choosing-by-metric.md)).
The skill's template says every conditional has three parts: (1) the parameters of the metric, (2) the value required to
move on, and (3) other conditions. Each part has its own field here, the first two split into a short, machine-read
setting and the conditional's own text (prose can hold ` > `, ` | ` and `]`, which the one-cell bracket form cannot).

## Where each field lives

The bracket cell of `cascading_conditionals` holds only short, machine-read settings: `name [key=value | key=value]`,
stages joined by ` > `. A conditional's own text (`instruction`, `rating`, `pass`, `when`) never goes in the bracket; it
lives in four JSON cells beside it, one per field, each from stage name to text (`cascading_conditionals_instruction`,
`cascading_conditionals_rating`, `cascading_conditionals_pass`, `cascading_conditionals_when`:
`esoi.structure.intent_registry.edges`). Edit them:

- **On a SPECS.md page**: a nested bullet under the stage's own bullet, bold label, sentence case after the colon:

  ```
  - self-rating [kind=idea | scale=specification-quality | tier=1 | by=either]
    - **Instruction**: The writer rates the specification on the specification quality scale...
    - **Pass**: Sound or Full in all three areas.
    - **When**: Each time a specification is written or changed.
  ```

  (`esoi specs pages apply` writes the edit back exactly: `esoi.understanding.readable_specs.spec_fields`,
  `esoi.understanding.specification_correction.spec_page_parse`.)
- **In the metric's CSV file**: the bracket cell for settings, and the four `cascading_conditionals_<field>` JSON cells
  for the text (`esoi specs set <metric_id> cascading_conditionals_instruction '{"stage": "text", ...}'`, or edit the
  cell directly: a JSON object from stage name to text, in the stage order, an id with no text left out).
- **At the remote-sync interface** (`esoi.understanding.remote_copy_sync`): `cascading_conditionals` is one text value
  (the bracket cell); each text field is a separate value, a dict from stage name to text (the same shape as any other
  edge field, `esoi.understanding.remote_copy_sync.remote_values`), with no id translation (a stage name is not a specification
  id). A consumer that wants one object per stage zips the settings it parses from the bracket with the four dicts by
  stage name; that assembly is the consumer's own, not this library's.

## (1) The parameters of the metric: settings

| Key | Meaning |
|---|---|
| `sample` | Which results log rows belong to this stage: `full` (the whole case set), `sample` (any `--sample N` run), an exact label (`sample:10`), or `only:<ids>`; blank means any. |
| `real` | `yes` when the stage calls a model, `no` for the free stage (a simulated model counts as `no`). |
| `kind` | `idea` for a stage that needs no implementation (qualitative questions converted to a number); needs `scale`. |
| `scale` | Where an idea stage's rating values are defined (`default`, a named scale, or a path). |
| `tier` | The stage's standard tier (1 to 99, or `final`): blank is inferred from `kind`, `real` and `sample` (the skill's principle 10). Written tiers never fall along the cascade, and `final` must be the last stage; **a final-tier stage needs no `pass`**, since nothing follows it to move on to. |
| `by` | Who performs the stage: `ai`, `human`, `both` (the two together) or `either` (an AI or a human, whichever is available). |
| `stop` | When a run of the stage stops early: `failure`, `failures:N`, `failure-if-one`, or `never`; blank takes the tier's default. |
| `inherits` | The name of a foundation metric's stage this one takes its gate from (`[builds_on]`, rule S47): the gate may tighten, never loosen, the foundation's. |
| `requires` | `<component>[:<floor>[:<runs>]]` or `<component>@<key>[:<floor>[:<runs>]]` (the floor is a pass rate or `peer`): a counting result an arm needs before this stage can choose it. With `@<key>` the arm's result is the component's run whose variant name carries `<key>=<arm>` (for example `end_to_end@route_arm` finds `qar_live@route_arm=examples_classifier` for the arm `examples_classifier`); of several bases the one with the most cases is taken, then the most runs, then the name. With the floor `peer` (`<component>[@<key>]:peer[:<runs>]`) the arm needs no number: it is selectable unless its pooled pass rate is significantly lower than the best arm's with a counting result there (two-sided exact Fisher test on the pooled pass counts, at the stage's `lead=significant:<alpha>` alpha, else 0.05); a single arm with a result meets it, and the blocked message names both rates and p. |
| `lead`, `lead-on`, `tie-break` | What lead a challenger needs over the selected arm, for the whole metric or a named part. |

## (2) The value required to move on

| Field | Form | Meaning |
|---|---|---|
| `gate` | setting (bracket) | `all-pass` (every case passed) or `competitive` (no strictly better comparable result). |
| `min-pass-rate` | setting (bracket) | A fraction floor on the pass rate; may accompany or replace `gate`. |
| `max-age-days` | setting (bracket) | A result older than this has expired (see the metric's `expiration` for the project-wide default). |
| `pass` | text (`cascading_conditionals_pass`) | The same bar, in words, for a person reading the specification: what passing means, so the machine-read `gate`/`floor` is not the only place it is written. It accompanies `gate`/`floor`; it does not replace them, since nothing but those two is evaluated to move the cascade on. Optional, and a final-tier stage needs none. |

## (3) Other conditions

| Field | Form | Meaning |
|---|---|---|
| `when` | text (`cascading_conditionals_when`) | Only the condition under which the conditional is worth running (a short qualifier: "after the idea tier passes", "once a person approved the spend"). Reported, never evaluated. |
| `instruction` | text (`cascading_conditionals_instruction`) | What is done in this conditional: the one field every conditional should eventually have (`esoi check`'s advisory rule S65 names the stages still missing one). |
| `rating` | text (`cascading_conditionals_rating`) | Optional: the definition of the rating or value this conditional produces, and who rates it and how ratings apply, when the metric's general `record` field does not already say so. |

## See also

- [Choosing by metric](../explanation/choosing-by-metric.md): the cascade as a whole, tiers, scales, expiration.
- [Write a cascade that stays one number](../how-to/write-a-cascade-that-stays-one-number.md): the how-to for building one.
- [A cascade runs one criterion](../explanation/a-cascade-runs-one-criterion.md).
