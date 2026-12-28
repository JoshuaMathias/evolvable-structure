# Use public evidence beside your own results

Why this exists: [Judge public evidence like a scientist](../explanation/judge-public-evidence-like-a-scientist.md). No model is
called and nothing here costs money.

Finding the evidence is a search like any other: do it as a small review ([knowledge search standard](../reference/knowledge-search-standard.md)).

## 1. Record the evidence

Keep one CSV row per reported number in `esoi/evidence.csv` (or name another file with `[evidence] file = "..."` in
`esoi.toml`). The columns are fixed:

```
evidence_id,candidate,dimension,measure,value,unit,better,comparator,source_url,source_kind,run_by_independent,method_disclosed,n,benchmark_status,date_published,date_checked,confounds,note
```

| Column | Allowed values |
|---|---|
| `dimension` | `quality`, `token_efficiency`, `speed`, `cost`, `reliability`, `safety`, `maintenance` |
| `better` | `higher`, `lower` |
| `source_kind` | `independent_benchmark`, `replication`, `peer_reviewed`, `vendor_reported`, `maintainer_reported`, `community_report`, `own_run` |
| `run_by_independent` | `yes`, `no`, `unknown` (did someone with no stake run it) |
| `method_disclosed` | `yes`, `partial`, `no` |
| `benchmark_status` | `live`, `saturated`, `archived`, `contamination_risk`, `unknown` |
| `confounds` | what else differed, separated by `;` (a different harness, prompt or tool set) |

`measure` names what was measured (`pass_rate`, `latency_p50`); `comparator` names the benchmark or setting it was measured on
(leave it empty when there is none). Dates are `2026-10-31`. `n` is the number of cases or runs, empty when unstated. Every
column except `comparator`, `n`, `date_published`, `confounds` and `note` must be filled; write `unknown` where a column allows it.

```
E1,fast-retriever,quality,pass_rate,0.71,fraction,higher,bench-1,https://example.org/a,independent_benchmark,yes,yes,500,live,2026-09-01,2026-10-30,,
E2,fast-retriever,quality,pass_rate,72,percent,higher,bench-1,https://example.org/b,replication,yes,partial,200,live,2026-10-02,2026-10-30,,
E3,fast-retriever,speed,latency_p50,0.4,s,lower,,https://example.org/c,vendor_reported,no,partial,,unknown,2026-10-20,2026-10-30,,
```

A malformed file is refused with every problem named by line and column. Nothing is dropped silently.

## 2. Grade and rank

```
esoi evidence list
esoi evidence grade
esoi evidence rank --weights quality=2,speed=1,cost=1
```

```python
from esoi import evidence

rows = evidence.load(Path("esoi/evidence.csv"))
params = evidence.params_for(config)                  # source weights from [evidence.agreement], see below
got = evidence.estimates(rows, None, params)         # {(candidate, dimension): Estimate}
est = got[("fast-retriever", "quality")]
print(est.grade, est.flags, est.needs_own_run, est.settle)

ranking = evidence.rank(rows, {"quality": 2, "speed": 1}, params)
for place in ranking.dimensions["quality"].ordered:
    print(place.rank, place.candidate, place.estimate.grade, place.reason)

ours = {"fast-retriever": (62, 100), "plain-retriever": (66, 100)}   # our own results as (passed, cases)
check = ranking.agrees_with_results(ours, dimension="quality")
print(check.verdict, *check.lines, sep="\n")                      # agree, conflict, mixed or insufficient
```

A conflict is information, not an error: our cases differ from the benchmark's or the public number does not hold for us. Our
own result still decides the selection. Two of our results are one result (a tie, neither agreeing nor conflicting) when the 95
percent Newcombe interval of the difference of their pass rates holds zero, so the noise of our own measurement decides, not a
margin. A bare score has no count to take noise from: `agrees_with_results(ours, tolerance=...)` then needs the absolute tolerance
you state and where it comes from.

## Where the weight of a source kind comes from

A source kind counts by how often what it reported agreed with our own cases: its weight is the lower end of the 95 percent
Wilson interval of (pairs of candidates it ordered as our own results did) over (pairs it ordered that we also measured). Record
the counts and where they were counted, in `esoi.toml`:

```toml
[evidence.agreement]
source = "pairs from `esoi evidence rank` against our results, 2026-12-16"
independent_benchmark = [45, 50]   # agreed, compared
vendor_reported = [1, 4]
```

A kind with no counts weighs 0: nothing is known, so nothing is credited, and its rows grade low until counts are recorded. Counts
with no `source` are refused. `evidence.params_for(config)` reads this record; `evidence.Params(kind=...)` takes weights directly
(each between 0 and 1, one for every source kind). A source kind of weight 1 earns the points the table leaves to the kind
(`Params.kind_span`, 4 of the 10).

## The grade, in short

A grade's scope: how far the published measurements of one candidate on one measure, all rows taken together, can stand in for a
run of our own. Every letter is defined across that whole scope (points of 10 after the caps below; `esoi evidence table` prints
each weight):

| Grade | Points | What it means for the candidate on this measure |
|---|---|---|
| A | 8 or more | Independent sources agree and disclose nearly their whole method: the number can rank the candidate on its own (weight 1.0). |
| B | 6 or 7 | A sound independent source, or agreeing sources with gaps in method: it ranks the candidate with some doubt (weight 0.9). |
| C | 4 or 5 | Useful but limited (one source, a partial method, an older or confounded run): it informs and ranks weakly (weight 0.75). |
| D | below 4, or vendor-side only | It cannot rank anything: shown, never added to a ranking, and our own run is needed. |


Each row earns points (source kind, independence, method disclosed, sample size, benchmark status, age, named confounds).
The best row gives a letter; then the letter is capped (one source: B at most; no independent source: C; vendor-side only: D),
raised one letter when two independent sources agree and lowered one when sources contradict. `esoi evidence table` prints every
weight with its reason; pass your own `evidence.Params(...)` to change one (the source kind weights are required, see above). Flags: `single_source`, `vendor_only`, `stale`,
`saturated`, `confounded`, `contradicts`, `no_method`, `unit_mismatch`, plus `contamination_risk` and, in a ranking,
`not_comparable`. `needs_own_run` is true below grade C or when `vendor_only`, `contradicts`, `unit_mismatch`, `saturated` or
`confounded` is raised, and `settle` says the one run that would settle it.

Units convert only through `evidence.UNITS` (seconds and milliseconds, percent and fraction, and so on). A unit outside the
table, or two units of different kinds for one measure, is `unit_mismatch`, never converted silently. Different measures or
different comparators are different bases and are never merged.

## 3. Show it in the cascade

`esoi cascade` prints, for each implementation of a solution that has evidence, a block labelled "public evidence for X
(others' measurements, not our result)" with the graded line per dimension. It is never counted as a result row, never enters
the standings and never chooses an implementation.

The mapping from a candidate to an implementation is the smallest honest one: the part of the implementation id after the colon,
or its `name`, equal to the candidate with case, underscores, hyphens and spaces ignored. If the public name differs, say so:

```toml
[evidence.aliases]
"vendor-model-v2" = "plain-retriever"
```

A cascade may name a stage `public`:

```
public [real=no | when=others measured it] > offline [sample=full | real=no | gate=all-pass] > ...
```

It needs `real=no`, its `when=` text is free, it needs no gate, and it holds no results. `esoi cascade` reads it as satisfied for an
implementation when evidence rows exist for it and the best grade is C or better. It never replaces our own first-stage result.

## 4. Skip runs whose answer is already public

For a public implementation (a published model, library or embedder) we do not re-run what an independent source has run. If
several benchmarks speak to the same intent, fit them into one metric: [fit public benchmarks into one generic metric](fit-public-benchmarks-into-one-generic-metric.md).

If a component's cases reproduce a public benchmark, say which one in a technical file beside the cases,
`evaluation/<component>/benchmark.txt` (the first line that is not blank or a `#` comment), or in the configuration:

```toml
[evidence.benchmarks]
rank_documents = "bench-1"
```

The name is matched, ignoring case, underscores, hyphens and spaces, with the `comparator` column of the evidence. When an
independent row (not vendor-reported, not run by the owner) exists for the arm's candidate on that benchmark, `esoi run` prints
it and refuses:

```
public result: fast-retriever pass_rate = 0.71 fraction on bench-1 (independent_benchmark, https://example.org/a, checked 2026-10-30)
esoi run: fast-retriever is not run: a public result already exists ... pass --differs "harness: ..." (or prompt, settings, corpus, metric), or --force "reason"
```

Run it only to learn what differs from the public number, and say what:

```bash
esoi run rank_documents --impl fast-retriever --record --differs "harness: our tool set and a longer context"
```

`--differs` must start with `harness`, `prompt`, `settings`, `corpus` or `metric`. `--force "GUARD: answer"` overrides any refusal. Either
is recorded in the row's `details`. `esoi run --stale` re-records an arm already run and does not ask again. A component with no
declared benchmark is never refused.
