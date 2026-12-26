# Install the skill

The author's own `evolvable-structure` skill is published here as a complete, self-contained folder: `skill/evolvable-structure/`.
It is plain markdown, starting from `SKILL.md`, which is written by Joshua and is the authority; `INDEX.md` routes to the other files.
It needs no repository checkout, no Python and no knowledge of any other project. Pick one way.

**What it costs.** Your agent reads more and writes more down. In [our study of long work](../../research/carrying-an-instruction/report.md) a session with ESOI cost about 60% more money and took 22% more time.

**The part that costs almost nothing** needs no skill. A project's `esoi/README.md` begins with what is decided already, why, and what was ruled out. To have every new session read it first, add this line to the project's own `CLAUDE.md` or `AGENTS.md`:

```
Before you plan or change anything, read "Already decided" in esoi/README.md, and don't start on what was ruled out or stopped.
```

To keep a decision there, with what was ruled out: `esoi override SOLUTION --implementation NAME --why "WHY" --ruled-out "SQLite: it needs a server" --by NAME --apply`. What you rule out is an alternative of that solution as well: one that isn't written down yet is added first, with `esoi new implementation SOLUTION SQLite --apply`.

## 1. Claude Code plugin marketplace

```
/plugin marketplace add JoshuaMathias/evolvable-structure
/plugin install evolvable-structure@esoi
```

Update later with `/plugin marketplace update esoi`. From a shell the same steps are `claude plugin marketplace add
JoshuaMathias/evolvable-structure` and `claude plugin install evolvable-structure@esoi`.

## 2. Download the folder (no code)

For every project of yours (one folder under your home):

```bash
mkdir -p ~/.claude/skills/evolvable-structure && curl -L https://codeload.github.com/JoshuaMathias/evolvable-structure/tar.gz/main | tar -xz --strip-components=3 -C ~/.claude/skills/evolvable-structure evolvable-structure-main/skill/evolvable-structure
```

For one project, run the same line from its root with `./.claude/skills/evolvable-structure` in place of
`~/.claude/skills/evolvable-structure`. Run it again to update; it overwrites the files it ships.

## 3. The `esoi` command

```bash
pip install esoi
esoi skill install                      # into ~/.claude/skills/evolvable-structure
esoi skill install --project PATH       # into PATH/.claude/skills/evolvable-structure
esoi skill install --dest DIR           # into DIR/evolvable-structure, for an agent with another skills folder
```

The command installs the copy bundled in the package. It stops if a different skill is already there; `--force` replaces it.

## 4. From Python (no skills folder)

A program that hands the skill to an agent reads it from the installed package: `esoi.skill_text()` returns `SKILL.md` of the
`evolvable-structure` skill and `esoi.skill_dir()` the folder holding it and the files it points to (both take a skill name and raise
`SkillError` when the package carries no such skill). See [the skill text API](../reference/skill-text.md).

## Other agents

The skill is plain markdown. An agent that reads a skills folder can use it where it is; any other agent can be pointed at
`SKILL.md` (and told to open `INDEX.md` for detail) as standing instructions or a first message.

## Limit or remove it

The skill's own description asks the agent to use it for nearly every request, and to have its helpers use it too. That is how its author works. To keep it to one project, install it in
that project's folder (way 2 or 3) instead of as a plugin for everything. To use it only when you ask, tell your agent so in its standing instructions, for example in `CLAUDE.md`: "Use evolvable-structure only when I name it."

**Remove it** the way you installed it: `/plugin uninstall evolvable-structure@esoi` for the plugin, or delete the folder `evolvable-structure` in `~/.claude/skills/` or in your project's `.claude/skills/`. Nothing else depends on it.

## Where the copy comes from

The skill is generated from the author's private skill, so there is one source of truth. Do not edit the copy by hand:
`esoi skill sync` overwrites it and `esoi skill check` fails when it is stale or leaks anything private. To use a different
source or add your own private terms, set `ESOI_SKILL_SOURCE` and `ESOI_SKILL_DENYLIST`; see
[implementations/python/esoi/structure/skill_distribution/skill.py](../../implementations/python/esoi/structure/skill_distribution/skill.py) for the configuration.
