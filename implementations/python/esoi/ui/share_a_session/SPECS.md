# Specifications of share_a_session

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../SPECS.md#ui)

## Problems

### prob-session-out-of-view

<!-- esoi-base: name=481240f5 description=b0e00d14 who_has_it=102a0fe1 significance=60359144 impediment=60b7a2cc constraints=3f364ea5 workarounds=6d895572 solution_ids=38036ec7 ideal_ids=b60b19d0 -->

**Name:** Session out of view

**Description:** While an AI works on an intent, its owner can't see at a glance what the work serves and where it stands, and what they say to it is lost in a conversation that ends.

**Who has it:** Intent owners who work with an AI over more than one sitting, and the AIs that act for them.

**Significance:** An owner who has lost the thread corrects late or not at all, answers the same question twice, and approves work whose purpose they can't check.

**Impediment:** A conversation shows the latest words and not the state of the work, and specifications show the whole intent and not this session.

**Constraints:** The owner's words are never changed or removed. The owner writes when they want to, in a tool they already use, and nothing interrupts them.

**Workarounds:** Scrolling back through the conversation, asking the AI for a summary, or keeping notes by hand.

**Solution ids:**
- [share-a-session](#share-a-session) (Share a session)

**Ideal ids:**
- [ideal-shared-view](#ideal-shared-view) (Shared view)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-shared-view

<!-- esoi-base: name=3b4b4c23 principle=37b4a42c state_description=f39df27b hints_of_measurement=bd200161 problem_ids=c46df006 solution_ids=38036ec7 -->

**Name:** Shared view

**Principle:** An owner and an AI that see the same purpose, state and answers correct each other early and never ask twice.

**State description:** I open one page over my first coffee. Before I've scrolled, I know what we are building, why, and which step it has reached. One line asks me to look at something; I look. On the other page I change a sentence I wrote last week, save, and go on with my day. By lunch the work has taken the new direction, and my sentence stands there as I wrote it.

**Hints of measurement:** How many of the questions about purpose, state and next step an owner answers right from the page alone; the share of the owner's words still there, unchanged, after the pages are renewed; how often something already answered is asked again.

**Problem ids:**
- [prob-session-out-of-view](#prob-session-out-of-view) (Session out of view)

**Solution ids:**
- [share-a-session](#share-a-session) (Share a session)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### share-a-session

<!-- esoi-base: name=9d58e473 approach=184cfc98 purpose=47b9b580 description=0bcfb161 out_of_scope=145d3eb5 measures_of_success=3b87a302 milestones=6e6d01b5 limitations=84302e1f knowledge=fa96bb22 parameters=aacf3b59 inputs=70160eee outputs=7b5eedca effects=cdc93c41 usage_notes=4875cb9b application_question=6a4814d7 problem_ids=c46df006 ideal_ids=b60b19d0 metric_ids=d010c393 interface_name=1e109708 implementations=fef5b75f selected=ea039aa3 authoritative_metric_id=d010c393 milestones_sentence=a9f9e311 -->

> Chosen now: [Two pages, renewed in place](#share-a-sessiontwo_pages) (it is the one selected and it leads the metric, 18 of 18 cases).

**Name:** Share a session

**Approach:** Keep two pages for a session, one mainly written by each side. Renew from the specifications what they hold, keep as it stands what a side wrote, and let the owner's page be the record of what was asked, decided and answered. Tell the AI what the owner changed once they stop saving, and nothing of what it wrote itself.

**Purpose:** Give an intent owner and the AI that acts for them one shared view of the work.

**Description:** Work with an AI has two authors, and each needs a place of their own. A page mainly for the AI shows the solution the session serves, the top intent, and the milestone being worked on inside the milestones it advances, all from the specifications, so it is current without being written twice. A page mainly for the owner holds their prompt, which may change over time, and every question with its answer, so what they decided stays where they can change it. What waits for them is worked out from that page and stands first on it, where they answer, so nobody has to say it. Because both are drawn from one set of plain data, the same session can be shown in an editor, a document or an application.

**Out of scope:** Choosing the next step, starting an AI, and moving a page between machines.

**Measures of success:** The share of questions about the work's purpose, state and next step that its owner answers right from the pages alone, with every word they wrote still there after the pages are renewed.

**Milestones:**
- pages-hold
  - **Sentence:** Every offline case passes: the sections are there in order, what the specifications hold is renewed, what a side wrote is unchanged, and what the owner changed is told without what the AI wrote.
- one-owner [metric=metric-share-a-session@tier-3]
  - **Sentence:** One owner answers the questions about their own session right from the pages alone.
- thirty-owners [metric=metric-share-a-session@tier-4]
  - **Sentence:** Thirty simulated owners, of differing background, do so for sessions of differing kind.

**Limitations:** The pages show what the specifications say, so a solution specified poorly is shown poorly. It can't tell whether the owner read them, and it sees only what they saved.

**Knowledge:**
- One file is primarily for the human to edit, with AI and automation maintaining it, and one file is primarily for the AI to edit. *(perspective; Joshua Mathias, 2026-12-25)* <!-- k-share-a-session-1 -->
- The owner's page is a record of what is happening for the intent owner on the command line with `esoi next`, where that is used; the first prompt belongs on it and can evolve over time. *(perspective; Joshua Mathias, 2026-12-25)* <!-- k-share-a-session-2 -->

**Parameters:** surface (where the pages are shown: Markdown files by default; another application renders the same facts)

**Inputs:**
- solution_id (the solution the session works on)
- person (the opaque key of the owner, as given to `esoi next --person`)
- page (the page as it stands)

**Outputs:**
- status_page (the AI's page: to review, containing solution, top intent, current milestone, now, history)
- answers_page (the owner's page: its status, their prompt, then each question and decision with its answer)
- needs (the decisions of the page by group: what is blocked until the owner answers, what only they can decide, what was decided for them, what they answered, what is done)
- facts (the same as plain data)

**Effects:** Writes the page named by --page, and nothing without it. `esoi session answers` also writes what each answer on the page says into the specifications and results, as `esoi next` would. The owner's page as the AI read it last is kept in esoi/interactions/, on this computer only.

**Usage notes:** `esoi session status SOLUTION --page FILE` whenever the milestone or the specifications changed; `esoi session answers --person KEY --page FILE` after `esoi next --person KEY`, and again whenever the owner typed an answer. An answer on the page is carried out with the command `esoi next` would have run, as the owner's words, once; one that doesn't fit is named with the reason and stays as it was typed. `esoi session wait --page FILE` ends once the owner changed their page and has not saved for a minute, or set its status, and prints what changed. `esoi session decide TITLE --page FILE --now --change --answer --why` adds a decision that the AI drafted, which the owner overrules by editing it; `--needs-you` says what only the owner can give, `--blocks` what stands still until then, `--sure` how sure the drafted answer is. `esoi session done NUMBER --page FILE` notes that one is carried out. `esoi session reply NUMBER --page FILE --answer WORDS` writes the owner's exact words from an application, never over another answer. `esoi session status PAGE` puts the owner's page in order, and `esoi next PAGE...` ranks what waits over several pages. `esoi session set Working --page FILE` writes the first line; Draft, Ready and Complete according to human are the owner's to write.

**Application question:** Where do you want to see what your AI is working on, and answer it?

**Problem ids:**
- [prob-session-out-of-view](#prob-session-out-of-view) (Session out of view)

**Ideal ids:**
- [ideal-shared-view](#ideal-shared-view) (Shared view)

**Metric ids:**
- [metric-share-a-session](#metric-for-share-a-session)

**Interface name:** SharedSession

**Implementations:**
- [two_pages](#share-a-sessiontwo_pages) (Two pages, renewed in place)
- [written_anew](#share-a-sessionwritten_anew) (Written anew each time)

**Selected:** [two_pages](#share-a-sessiontwo_pages) (Two pages, renewed in place)

**Authoritative metric id:** [metric-share-a-session](#metric-for-share-a-session)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### share-a-session:two_pages

<!-- esoi-base: name=1deabc51 description=0bef3913 advantages=fa38e781 disadvantages=49c43732 artifacts=94997f93 solution_id=38036ec7 uses_solution_ids=d3af1813 -->

**Name:** Two pages, renewed in place

**Description:** The AI's page has six sections. Three are written again from the specifications at every renewal, together with the milestone line under the title: Containing solution, Top intent and Current milestone. Three are the session's own and are never touched: To review, Now and History, with any section somebody adds. The owner's page is added to, and an empty answer is filled in; nothing else on it changes. What the owner types behind "Answer:" is carried out by the questions and commands of `esoi next`, once; a changed answer replaces the earlier one, which is kept. `esoi next` is the command that tells an owner their next step as a question: each question it asked is put at the end of the page once, whole, with its choices, and an answer given on the command line is written where the answer is still empty. `esoi session wait` compares the page with a copy of it as the AI read it last. Whatever a command writes for the AI is written into that copy too, so only the owner's own edits differ. What needs the owner is worked out from their page: a decision with "Needs you:" waits until words stand in it that no command wrote, whatever they are and however they are labelled. The page is put in groups, what stops work first, by the order that `esoi next` has for a person, with their own factors first where they set them. Whole decisions move, once the page has not been saved for a minute, and nothing is written when a line would get lost. One that waits has the place to type right under its title. An id and the last number the owner has seen stand in a comment on the page. It looks once a second and needs no service that runs in the background.

**Advantages:** Because the page never holds a second copy of the specifications that somebody has to keep current, the purpose and milestone it shows are the ones the work is judged by. Because nothing the owner wrote is touched, the owner can change their prompt or an answer at any moment and find it as they left it. Because the copy is kept, an edit made while the AI was busy, or while nothing waited, is told the next time. Because the order is made on the page where the owner answers, it can't say that something waits which they answered.

**Disadvantages:** Words typed into the three sections drawn from the specifications are replaced at the next renewal, so a correction there has to be made in the specification. An answer typed on the owner's page changes a specification only once somebody runs `esoi session answers`. A question that asks for something to be done, and not for words, still needs its command. An AI that edits the page by itself, and not by command, is told its own edit as the owner's. "By: AI" stays under a decision that the owner changed. On a page that no command drafted, only words below "By:" are known to be the owner's; a changed answer above it is seen once "By:" says so. What the owner has seen is known only by their saving the page, so what they only read stays marked as new. What can't be undone or costs money is found by a list of words, which misses some.

**Artifacts:**
- [implementations/python/esoi/ui/share_a_session/interface.py](interface.py)
- [implementations/python/esoi/ui/share_a_session/session_page.py](session_page.py)
- [implementations/python/esoi/ui/share_a_session/owner_page.py](owner_page.py)
- [implementations/python/esoi/ui/share_a_session/needs.py](needs.py)

**Solution id:** [share-a-session](#share-a-session) (Share a session)

**Uses solution ids:**
- [record-the-latest-interaction](../../structure/intent_registry/record_the_latest_interaction/SPECS.md#record-the-latest-interaction) (Record the latest interaction)
- [evolve-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### share-a-session:written_anew

<!-- esoi-base: name=dad7a47d description=a55a5989 advantages=ed048699 disadvantages=e10d3307 artifacts=2daac690 solution_id=38036ec7 baseline=1264c047 -->

**Name:** Written anew each time

**Description:** Both pages are written whole every time: the AI's page from the specifications, the owner's page from the record of what `esoi next`, the command that asks an owner their next step, asked and was answered. The owner's prompt and the sections To review, Now and History are in neither source, so they start empty again at each renewal and have to be kept somewhere else.

**Advantages:** It is the simplest: nothing on a page has to be recognized.

**Disadvantages:** What either side added to a page by hand is gone at the next renewal.

**Artifacts:**
- [implementations/python/evaluation/components/share_a_session/impls/written_anew.py](../../../evaluation/components/share_a_session/impls/written_anew.py)

**Solution id:** [share-a-session](#share-a-session) (Share a session)

**Baseline:** 2026-12-25: the baseline of a generated page, kept to measure against.

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Share a session

<!-- esoi-base: purpose=1289f746 limitations=d54b099e cascading_conditionals=4c410311 formula=740fdc59 expiration=e5034091 solution_ids=38036ec7 measuring_solution_ids=f9028ead command=3a7f99ee run_policy_ids=a8083038 cascading_conditionals_instruction=9d5b91d3 cascading_conditionals_pass=a132d29f cascading_conditionals_when=016f65ca parameters=5e8ee303 -->

**Metric id:** metric-share-a-session · **Measures:** [share-a-session](#share-a-session)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of cases in which the pages of a session tell its owner what the work serves, where it stands and what is asked of them, with every word a side wrote still there.

**Limitations:** The offline stage sees whether the right text is on the page, not whether a person takes it in; the stages with owners do.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before it is built, the intent owner, or an AI acting as them, reads the specification and answers how likely the pages would keep an owner in the picture.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- pages [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Pages are made and renewed from declared specifications and from pages edited by hand; the sections, their order, the milestones and every word kept are compared. No model is called.
  - **Pass:** Every case passes.
  - **When:** After the idea stage passes.
- one-owner [sample=only:OWNER-01 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One owner reads the pages of their own session and says what it serves, where it stands and what is asked of them; each answer is checked against the specifications and the work.
  - **Pass:** Every answer is right.
  - **When:** After the pages stage passes.
- thirty-owners [sample=only:OWNER-* | real=yes | tier=4]
  - **Instruction:** Thirty simulated owners, of differing background, do the same for sessions of differing kind.
  - **When:** After one owner passes.

**Expiration:** Results expire when the sections of a page change; a tier's result otherwise stands.

**Solution ids:**
- [share-a-session](#share-a-session) (Share a session)

**Measuring solution ids:**
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Command:** esoi run share_a_session --impl two_pages; esoi run share_a_session --impl written_anew

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the page says what the work serves, where it stands and what is asked, and keeps every word a side wrote. Perspective: the intent owner.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Parent metric ids:** text` to fill one): Parent metric ids.
