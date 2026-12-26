# See where a session with an AI stands

When an AI works for you over more than one sitting, keep two pages, in any editor. One is mainly for you to write, one mainly for the AI.

**The AI's page** says what needs your review, which solution the work is on and what it serves, which milestone it has reached inside the
larger ones, and what is being done now:

```
esoi session status SOLUTION --page work.status.md
```

The containing solution, the top intent and the milestones come from the specifications each time. "To review", "Now", "History" and any
section you add stay as they are.

**Your page** holds your prompt, which you may change whenever you see it more clearly, then every question with its answer:

```
esoi next --person KEY
esoi session answers --person KEY --page work.md
```

The second command carries out what you typed behind "Answer:" since the last time, as if you had given it to `esoi next`, and adds what
`esoi next` asked since. It says what it took and what that changed. When you change an answer, the new one replaces the earlier one. An
answer that doesn't fit stays as you typed it, and the command says why.

An application can show the same on a surface of its own: `esoi.run("share-a-session", ".", "SOLUTION")` returns it as plain data.
