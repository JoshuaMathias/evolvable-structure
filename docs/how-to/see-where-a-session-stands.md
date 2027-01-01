# Work with an AI on one page, over days

You write in a text file, in any editor. An AI works from it, asks and decides there, and hears from you whenever you save. You run no
command: the AI does. What you both need is one folder on one computer.

To begin, install the program. This is newer than release 0.21.0, so until the next one take it from here:

```
pip install --upgrade esoi
```

Run `esoi init` in a new folder, write what you want into `work.md`, and tell your AI:

> Work with me on work.md in this folder. How: docs/how-to/see-where-a-session-stands.md of github.com/JoshuaMathias/evolvable-structure.

## What it looks like

You wrote one sentence. The AI added a question, and a decision that it drafted so that the work can go on without you:

```
Status: Working

I want to sell my bread on Saturdays, without tiring my knees.


# Questions and answers


## 1. What gets in the way of this now? One sentence is enough.
<!-- esoi a-36d7d8b244 -->

About:   sell-bread
Answer:
By:


## 2. Where the oven stands

Now:     The oven is on the floor, so you kneel for each loaf.
Change:  Put it on the kitchen table.
Answer:  Yes, on the table.
Why:     You said your knees hurt from kneeling.
By:      AI
```

You type behind the first "Answer:", write over the second, and save. A minute after your last save the AI is told, and only what you changed:

```
@@ ## 2. Where the oven stands
 Now:     The oven is on the floor, so you kneel for each loaf.
 Change:  Put it on the kitchen table.
-Answer:  Yes, on the table.
+Answer:  No, the table wobbles. On two crates.
```

## What you can do

- **Change anything at any time**, also your first sentence or an answer from last week. Nothing you wrote is changed or removed.
- **Answer in your own words, or with the number of a choice.** An answer may take several lines. An answer that can't be used stays as you
  typed it, and the AI is told why.
- **Overrule a decision** by editing its answer, or by adding a line under it. A decision holds until you do.
- **Say where it stands** in the first line:

| The first line | Who writes it | What it means |
|---|---|---|
| `Status: Draft` | you | You are still writing. The AI finishes the step it is on and waits |
| `Status: Ready` | you | Go. The AI hears of it within seconds |
| `Status: Working` | the AI | It is on it. You can go on writing |
| `Status: Complete according to AI` | the AI | It thinks it is done, and you look |
| `Status: Complete according to human` | only you | You accept it |

## What the AI does

The AI writes on your page only with these commands, so that its own words are never taken for yours. KEY is a short name for you.

```
esoi session wait --page work.md                        # ends once you changed the page, and says what changed
esoi session set Working --page work.md                 # the first line
esoi next --person KEY                                  # finds the next question for you
esoi session answers --person KEY --page work.md        # puts it on the page, and carries out what you typed behind "Answer:", once
esoi session decide "Where the oven stands" --page work.md --now "..." --change "..." --answer "..." --why "..."
```

It starts with `wait`, does what the page asks, and then waits again. After a restart, or when you wrote while nothing waited, `wait` tells what it
missed. What `answers` carries out is written into the project's files as if you had typed it at `esoi next`, the command that asks
you one question at a time. A changed answer takes the place of the earlier one.

**Your page is kept in groups**, what stands still first: "Blocked until you answer", "Only you can decide, whenever you like", "Decided for you: change what you disagree with",
"Answered" and "Done". Whole decisions move; their numbers and your words stay. It is worked out from the page, so any words of yours behind "Your answer:" or on a line below the decision are the
answer: "ok" is enough. When it can't tell, as with "which one is cheaper?", it goes on waiting.

```
# Blocked until you answer


## 7. Order the flour

Needs you: your ok by January 3, it costs money
Your answer:
```

Within a group, what stops work comes first, then the soonest date, then what stops the most, then what can't be undone, goes out in your name or costs money, then the answer the AI is least sure of, then the newest. To put something else first, write for
example `order = ["due", "stops work"]` under `[session]` in `~/.esoi/settings.toml`, or in the project's `esoi.toml`.

```
esoi session decide "Order the flour" --page work.md ... --needs-you "your ok by January 3, it costs money" --blocks "the first baking day" --sure 0.7
esoi session reply 7 --page work.md --answer "ok"       # your exact words from another application, never over an answer that stands there
esoi session done 2 --page work.md                      # carried out
esoi session status work.md                             # puts the page in its groups, once you have not saved for a minute
esoi next work.md garden.md                             # one list of what waits for you, over several pages
```

**The AI has a page too.** `esoi session status SOLUTION --page work.status.md` shows what the work is for, which milestone it has reached and
what you should review. SOLUTION is the id of what is being worked on (`esoi find "WORDS"` finds it). The first part comes from the
project's files each time. "To review", "Now" and "History" stay as they were written.

## What it doesn't do

- **It doesn't start an AI.** Somebody has to be waiting; until then your words stay on the page.
- **It doesn't bring the page to another computer.** Use what you have for files. What the AI has read is remembered on its own computer.
- **It sees only what you saved.** If your editor asks whether to load the page again because it changed, say yes before you go on writing.
- **It can't stop an AI that edits the page by hand.** Ask it to use the commands.
- **"By: AI" stays** under a decision you changed. Write your name there if you like.

An application can show the same on a surface of its own. This returns both pages as plain data, yours under `owner`, with its decisions by group under its `needs`; without `page` it is the
AI's alone:

```python
esoi.run("share-a-session", {"project": ".", "solution_id": "SOLUTION", "page": "work.md"})
```
