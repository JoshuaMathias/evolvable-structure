# A strategy and its theory are one ladder

A strategy says what to do. A theory says why things happen. In ESOI they are the same steps, read in two directions.

## One step

Take someone who wants to sleep more deeply.

| Side of the step | Example | In ESOI |
|---|---|---|
| What to do | Make the bedroom darker | A solution |
| Why it works | The darker the room, the deeper the sleep | The principle of an ideal |

The second line is a law: a statement that cases could contradict. It names a cause (how dark the room is) and an effect (how deep the sleep is). A solution
is worth choosing when it moves the cause that a law names.

## The next step down

"Make the bedroom darker" may be all the person needs. If they don't know how, the cause becomes the next goal, and the same question is asked again: what makes
a bedroom darker?

```mermaid
flowchart TD
    G["Goal: sleep more deeply"]
    L1["Why: the darker the room, the deeper the sleep"]
    S1["What: make the bedroom darker"]
    L2["Why: the less light gets past the window, the darker the room"]
    S2["What: hang lined curtains"]
    G --> L1 -->|guides the choice of| S1
    S1 -->|its cause is the next goal| L2 -->|guides the choice of| S2
```

- **Read down, it is a strategy.** Each law guides the choice of something more specific to do.
- **Read up, it is a theory.** Each step works because of the law above it.
- **The effect of a law is the cause named one level above it.** That is what joins the levels. "Lined curtains keep the room warm" may be true, and it doesn't belong
  on this ladder.
- **It ends where the person can simply do the step:** they know how to begin, and have what it takes. One person stops at the first level, another needs three.

It isn't a strict tree. One solution can serve several laws, and one law can be served by several solutions.

```python
def strategy(goal, person):
    for law in best_theory(goal).laws:             # what does this state depend on?
        if not law.can_be_acted_on: continue       # it still informs the choice
        for solution in choose_solutions(moves=law.cause, direction=law.direction):
            yield law, solution
            if not person.can_simply_do(solution):
                yield from strategy(law.cause, person)
```

## Every set of solutions implies a theory

To choose a set of solutions is to claim that the result depends on what they move. So a set of solutions can be read as a theory, and each of its reasons as an
ideal. This helps in both directions:

- **A law that no solution serves** shows what the strategy leaves out.
- **A solution that no law explains** is either not needed, or shows what the theory has missed.

[Measure fit with theory](../../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/README.md) finds both. The set as a whole can also do better or worse
than its parts suggest, since one solution can strengthen or undo another. So compare whole sets on the result they are for, and not only one part at a time.

## One flow through every level

The levels sort solutions by what they are for. Carrying them out is one flow that passes through all of them: airing the bedroom, a part of "cooler room", may come between two
steps of "calmer mind". So a level is not a turn that has to end before the next one starts. Interfaces keep the two views in agreement:

- **The same thing has the same name everywhere.** `attention` in one solution is `attention` in the next, at every level, so what one gives another can take.
- **A solution's interface is what crosses its border.** Its inputs are what the solutions inside it need from elsewhere. Its outputs are what they give that is used elsewhere. What
  one of them gives only to another inside stays inside.
- **Nothing is read before something gives it, and nothing is given that nobody uses.** Writing the whole flow once, as code, shows both.

## One ideal, served from another intent

An intent that is shared by many people holds the ideals. A person's own strategies belong to that person's intent, and they are not one more level of the shared one. The person picks the ideals that
apply and serves them as it suits their life. One strategy may serve several ideals, also ideals of different solutions, and one ideal may need several strategies. So the question to
ask of a personal strategy is not "which solution is this under?" but "which ideals does it serve?", and of the whole set: "is any ideal served by nothing?" *Measure fit with theory* asks exactly this.

This is what makes ideals reusable. A law holds for everyone in the context it states, while the problems differ from person to person and from month to month. Someone who recognizes a problem can start from the
ideals and solutions that others found for it.

A metric compares implementations by how well they achieve the ideals of their solution, so every measuring solution already rests on theory through those ideals. It needs no separate
setting for it. *Measure fit with theory* is for the time before there are results.

## A theory is an implementation

"Why do people sleep deeply?" is a question, and in ESOI a question of this kind is a solution, [Explain a phenomenon](../../implementations/python/esoi/structure/reach_an_intended_state/theory-guided-strategy/README.md).
Each theory that answers it is one implementation, written as an intent. Each solution inside the theory explains one part and gives one law. Theories are then compared as any implementations are,
by one metric: how well their laws hold, and how much they say.

## What a theory can't tell

That deep sleep is worth having is not a law. No case could contradict it. It is a value. Values come from root assumptions: the ones the owner of the intent states and, where
the owner states none, [ESOI's own](../../implementations/python/esoi/standards/apply_philosophy/SPECS.md). A theory says what follows from what, and the owner says which of it to want. So the root of a strategy is always someone's intention.

A sentence that tells someone what to do, such as "avoid screens at night", is neither a law nor a value. It is a solution. When an ideal's principle reads like that, ask why it
works, and the answer is the principle.
