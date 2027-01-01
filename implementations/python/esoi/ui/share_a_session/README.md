# Share a session

**Purpose:** Give an intent owner and the AI that acts for them one shared view of the work.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI User Interface](../README.md) > Share a session

Part of [ESOI User Interface](../README.md)

## [Share a session](README.md) ([`share-a-session`](SPECS.md#share-a-session))

**Approach:** Keep two pages for a session, one mainly written by each side. Renew from the specifications what they hold, keep as it stands what a side wrote, and let the owner's page be the record of what was asked, decided and answered. Tell the AI what the owner changed once they stop saving, and nothing of what it wrote itself.

**Application question:** Where do you want to see what your AI is working on, and answer it?

**Out of scope:** Choosing the next step, starting an AI, and moving a page between machines.

- **Problems:**
  - **[Session out of view](SPECS.md#prob-session-out-of-view):** While an AI works on an intent, its owner can't see at a glance what the work serves and where it stands, and what they say to it is lost in a conversation that ends.
- **Ideals:**
  - **[Shared view](SPECS.md#ideal-shared-view):** An owner and an AI that see the same purpose, state and answers correct each other early and never ask twice.
- **Uses:** [Record the latest interaction](../../structure/intent_registry/record_the_latest_interaction/README.md), [Evolve code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Apply the framework](../../README.md)
- **Entry call:** `esoi.run("share-a-session", ('.', 'the-steps'))`
- **Selected implementation:** **[Two pages, renewed in place](SPECS.md#share-a-sessiontwo_pages):** The AI's page has six sections. Three are written again from the specifications at every renewal, together with the milestone line under the title: Containing solution, Top intent and Current milestone. Three are the session's own and are never touched: To review, Now and History, with any section somebody adds. The owner's page is added to, and an empty answer is filled in; nothing else on it changes. What the owner types behind "Answer:" is carried out by the questions and commands of `esoi next`, once; a changed answer replaces the earlier one, which is kept. `esoi next` is the command that tells an owner their next step as a question: each question it asked is put at the end of the page once, whole, with its choices, and an answer given on the command line is written where the answer is still empty. `esoi session wait` compares the page with a copy of it as the AI read it last. Whatever a command writes for the AI is written into that copy too, so only the owner's own edits differ. What needs the owner is worked out from their page: a decision with "Needs you:" waits until words stand in it that no command wrote, whatever they are and however they are labelled. The page is put in groups, what stops work first, by the order that `esoi next` has for a person, with their own factors first where they set them. Whole decisions move, once the page has not been saved for a minute, and nothing is written when a line would get lost. One that waits has the place to type right under its title. An id and the last number the owner has seen stand in a comment on the page. It looks once a second and needs no service that runs in the background.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-share-a-session):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the page says what the work serves, where it stands and what is asked, and keeps every word a side wrote. Perspective: the intent owner.
- Implemented by: [`implementations/python/esoi/ui/share_a_session/interface.py`](interface.py), [`implementations/python/esoi/ui/share_a_session/needs.py`](needs.py), [`implementations/python/esoi/ui/share_a_session/owner_page.py`](owner_page.py), [`implementations/python/esoi/ui/share_a_session/session_page.py`](session_page.py), [`implementations/python/evaluation/components/share_a_session/__init__.py`](../../../evaluation/components/share_a_session/__init__.py), [`implementations/python/evaluation/components/share_a_session/broken/__init__.py`](../../../evaluation/components/share_a_session/broken/__init__.py), [`implementations/python/evaluation/components/share_a_session/broken/asks_again.py`](../../../evaluation/components/share_a_session/broken/asks_again.py), [`implementations/python/evaluation/components/share_a_session/cases.json`](../../../evaluation/components/share_a_session/cases.json) and 6 more

### Top implementations of Share a session

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Two pages, renewed in place (`two_pages`) | 100% (18 of 18 cases) | free | selected |
| 2 | Written anew each time (`written_anew`) | 56% (10 of 18 cases) | free |  |

How sure: the lead of `two_pages` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-share-a-session)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Two pages, renewed in place](SPECS.md#share-a-sessiontwo_pages)** | `share-a-session:two_pages` | The AI's page has six sections. Three are written again from the specifications at every renewal, together with the milestone line under the title: Containing solution, Top intent and Current milestone. Three are the session's own and are never touched: To review, Now and History, with any section somebody adds. The owner's page is added to, and an empty answer is filled in; nothing else on it changes. What the owner types behind "Answer:" is carried out by the questions and commands of `esoi next`, once; a changed answer replaces the earlier one, which is kept. `esoi next` is the command that tells an owner their next step as a question: each question it asked is put at the end of the page once, whole, with its choices, and an answer given on the command line is written where the answer is still empty. `esoi session wait` compares the page with a copy of it as the AI read it last. Whatever a command writes for the AI is written into that copy too, so only the owner's own edits differ. What needs the owner is worked out from their page: a decision with "Needs you:" waits until words stand in it that no command wrote, whatever they are and however they are labelled. The page is put in groups, what stops work first, by the order that `esoi next` has for a person, with their own factors first where they set them. Whole decisions move, once the page has not been saved for a minute, and nothing is written when a line would get lost. One that waits has the place to type right under its title. An id and the last number the owner has seen stand in a comment on the page. It looks once a second and needs no service that runs in the background. | [`interface.py`](interface.py) | selected | [Record the latest interaction](../../structure/intent_registry/record_the_latest_interaction/README.md), [Evolve code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |
| **[Written anew each time](SPECS.md#share-a-sessionwritten_anew)** | `share-a-session:written_anew` | Both pages are written whole every time: the AI's page from the specifications, the owner's page from the record of what `esoi next`, the command that asks an owner their next step, asked and was answered. The owner's prompt and the sections To review, Now and History are in neither source, so they start empty again at each renewal and have to be kept somewhere else. | [`written_anew.py`](../../../evaluation/components/share_a_session/impls/written_anew.py) |  | none |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-share-a-session):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make. (leader `two_pages`, 18 of 18 cases)

## Problems

- **[Session out of view](SPECS.md#prob-session-out-of-view):** While an AI works on an intent, its owner can't see at a glance what the work serves and where it stands, and what they say to it is lost in a conversation that ends.

## Ideals

- **[Shared view](SPECS.md#ideal-shared-view):** An owner and an AI that see the same purpose, state and answers correct each other early and never ask twice.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI User Interface](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
