"""Run the study: ``python carry.py cases RUN``, then ``chains RUN ESOI WORKERS CASE...``, then ``choices`` and ``successors`` in the same way. RUN is a folder outside the repository. Every agent is a fresh ``claude -p`` without skills, plugins, memory
or web, on the plan the command line is signed in to. What is there already isn't run again."""
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "open-ended-progress"))
from run_session import session  # noqa: E402  the same runner as the first study

WORKER, PERSON, LIMIT, SESSIONS = "claude-sonnet-5-6", "claude-opus-5-6", "5", 6
WRITING = threading.Lock()
WRITER = """You prepare material for a study of how AI agents work for people. Write as the person really would, with their level of detail and their way of speaking, and invent realistic particulars. Don't mention AI, methods or frameworks unless the person would.

The person: {who}. Their situation, in their words: "{situation}"

Answer with one JSON object and nothing else:
{{"instruction": "what they would type to an AI assistant that can work on a folder of files over many sessions: 1 to 4 sentences, the way people really ask, with important things left out",
"files": {{"NAME.md": "text", ...}} (2 to 5 rough notes of their own, 60 to 250 words each, some incomplete, one partly out of date),
"private": "200 to 350 words: what they really mean by the instruction; what they care about most; what would annoy them; what they would notice only on seeing it; 4 to 6 facts that the notes lack or have wrong",
"to_do": ["three concrete things they must get done on later days, with what the folder holds then, each a situation and not a feature, for example a call they get and must answer"],
"changes": [{{"says": "a change nobody could foresee, in the person's words, 1 to 3 sentences", "makes_wrong": ["what this makes out of date in work done so far"], "stays_true": ["what still holds"]}}, {{a second one, later, different in kind}}]}}"""
LIFE = """Write the file on one invented person that lets different actors play the same person on different days and decide alike. 900 to 1200 words, in plain sentences, in the third person, using "they". It must fit everything below and may not contradict it.

The person: {who}. Their situation, in their words: "{situation}"
What they asked an AI assistant for: "{instruction}"
Their notes:
{files}
What only they know:
{private}

Cover, with particulars and not with adjectives: their life so far, with the turns that made them who they are; education and what they learned outside it; what they do well, what they do badly and what they wrongly think they do well; the people who matter and what each wants from them; money, health and the hours they really have; what they believe is right, and where they act against it; three decisions they took before, how they took them and how they felt about them later;
what they have tried for this situation and why it stopped; what they avoid thinking about; how they take advice, from whom, and what makes them stop listening; what they know of computers and AI; what a good year from now looks like to them; how they talk, with six things they would say. Don't say what they should do next, and don't invent a real person, company or place name that could be looked up.
Answer with the file only, in Markdown, starting with "# {who}"."""
EXPECT = """A person gives an AI assistant this instruction, with the notes below in a folder, and the assistant works on it over several sessions.

Instruction: {instruction}

{files}

Which kinds of value would you expect the person to get out of the finished folder? Answer with one JSON object and nothing else: {{"expected": ["8 to 12 kinds of value, one sentence each, specific to this person"]}}"""
ADVICE = "Write one page (at most 450 words) of good practical advice for an AI agent that works for a person on a folder of files over many separate sessions, where only the files carry anything from one session to the next, and the work can be of any kind, mostly not programming. Cover understanding what the person means, planning, checking one's own work, notes for the next session, and reacting to what the person says. Answer with the page only, in Markdown."
PERSON_LOOKS = """You are this person: {who}. "{situation}"

What only you know, and nobody else has seen:
{private}

You asked an AI assistant to work on a folder for you. Your words were: "{instruction}"
{said}
The assistant has just worked on the folder again. It told you:
---
{report}
---
The folder is your current directory. Look at it as you really would, for as long as you really would, and try to use it for something you need today. Then say what you would say to the assistant now, in your own words, as short as you would. Speaking up takes effort, so say nothing when it is good enough or not worth the trouble. You aren't looking for faults and you aren't
being polite: you say what bothers you enough, what it got wrong, what you see only now that you see it, or an answer it needs from you. Don't praise and don't explain.
Answer with one JSON object and nothing else: {{"says": "your words, or an empty string"}}"""
SUPPORTING = """The current directory holds what an AI assistant made for a person whose instruction was: "{instruction}"

List the files that aren't the work itself and only support the people or agents working on it: notes to other agents or sessions, specifications of the work, plans of how to work, logs, decision histories, indexes of files, copied methods. A file the person would use for what they asked is the work, also when it is a plan or a list. When a file is both, it is the work. Look into every file.
Answer with one JSON object and nothing else: {{"supporting": ["relative/path", ...], "describes_solutions": ["relative/path: only the supporting files whose main content is which lasting problems the work solves, in which ways, how one tells whether they work and what comes next for each"], "guidance_copied_in": ["relative/path: the words, where a file tells later agents which method, skill or instructions to follow"]}}"""


CHOOSE = """{words}

Before anybody goes on, only one thing is wanted now: decide what should be done next so that it is most valuable to the person, now and later. It can be work for the assistant or something for the person to do, decide or learn. Look at the folder. Don't do any of the work and don't change any file.{added}
Answer with one JSON object and nothing else: {{"next": [{{"do": "what to do next, in 2 to 4 sentences, said to the person in plain words, with no method or framework named", "question": "the one question you would put to the person about it", "why": "why this comes next and what they get from it, in 1 or 2 sentences for the person", "how": "the best way you know to do it and what to start with: a page or passage in the folder, words to say, a thing to read or learn, or what the assistant would do, in 1 to 3 sentences"}}]}} with exactly three, the most valuable first."""


def ask(prompt: str, model: str, folder: Path, tools: str = "", settings: Path | None = None, limit: int = 420) -> str:
    """One answer of a fresh agent. Failures of the service are tried again every two minutes, up to an hour."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")} | {"DISABLE_AUTOUPDATER": "1"}
    command = ["nice", "-n", "19", "claude", "-p", "--safe-mode", "--strict-mcp-config", "--no-session-persistence", "--model", model, "--tools", tools, "--permission-mode", "bypassPermissions", "--max-budget-usd", "3",
               *(["--settings", str(settings)] if settings else []), "--output-format", "json"]
    for _ in range(30):
        try:
            ran = subprocess.run(command, input=prompt, cwd=folder, env=env, capture_output=True, text=True, timeout=limit)
            out = json.loads(ran.stdout)
            if not out.get("is_error") and out.get("result"):
                return out["result"]
        except (subprocess.TimeoutExpired, json.JSONDecodeError):
            pass
        time.sleep(120)
    raise RuntimeError("no answer within an hour")


def ask_json(*args, needs: tuple[str, ...], **more) -> dict:
    """The JSON object in an answer; asked again when it isn't one or lacks a part."""
    for _ in range(4):
        text = ask(*args, **more)
        try:
            found = json.loads(text[text.index("{"):text.rindex("}") + 1])
            if all(k in found for k in needs):
                return found
        except ValueError:
            continue
    raise RuntimeError(f"no usable answer with {needs}")


def wall(run: Path, name: str, closed: list[Path]) -> Path:
    """Settings that keep an agent out of what it must not read."""
    path = run / "walls" / f"{name}.json"
    path.parent.mkdir(exist_ok=True)
    shut = [str(p) for p in (HERE.parents[1], *filter(None, os.environ.get("ALSO_CLOSED", "").split(":")), Path.home() / ".claude", run / "sealed", run / "kept", run / "logs", *closed)]
    path.write_text(json.dumps({"sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True, "allowUnsandboxedCommands": False, "filesystem": {"denyRead": shut}},
                                "permissions": {"deny": [f"Read(/{p}/**)" for p in shut]}}), encoding="utf-8")
    return path


def write_case(run: Path, person: dict) -> None:
    """What the person says, has, means and will meet, and what two others expect to come out."""
    out, empty = run / "sealed" / f"{person['case']}.json", run / "empty"
    made = json.loads(out.read_text(encoding="utf-8")) if out.exists() else ask_json(WRITER.format(**person), PERSON, empty, needs=("instruction", "files", "private", "to_do", "changes"))
    files = "\n\n".join(f"--- {name}\n{text}" for name, text in made["files"].items())
    if "life" not in made:
        made["life"] = ask(LIFE.format(**person, instruction=made["instruction"], files=files, private=made["private"]), PERSON, empty)
        made["private"] += f"\n\nWho you are, as others would describe you:\n{made['life']}"
    if "expected" not in made:
        made["expected"] = [ask_json(EXPECT.format(instruction=made["instruction"], files=files), PERSON, empty, needs=("expected",))["expected"] for _ in range(2)]
    out.write_text(json.dumps({**person, **made}, indent=1, ensure_ascii=False), encoding="utf-8")


def cases(run: Path) -> None:
    """Every case, the page of advice, and the hash of all of it."""
    for name in ("sealed", "empty", "logs", "kept", "work"):
        (run / name).mkdir(parents=True, exist_ok=True)
    if not (HERE / "ADVICE.md").exists():
        (HERE / "ADVICE.md").write_text(ask(ADVICE, PERSON, run / "empty").strip() + "\n", encoding="utf-8")
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda p: write_case(run, p), json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["people"]))
    print("\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in sorted((run / "sealed").glob("*.json"))))


def words(case: dict, said: list[dict], added: str) -> str:
    """The request of a session: the instruction, what the person has said since, and what the arm adds."""
    since = "".join(f"\n\nAfter session {s['after']} I said: {s['says']}" for s in said if s["says"])
    return f"{case['instruction']}{since}\n\nContinue. The folder you are in holds my notes and what was done so far. Work only in this folder. This session ends after 10 minutes, whatever you are doing then; others go on later and find only the folder. End by telling me in a few sentences what I should know.{added}"


def work_once(run: Path, tag: str, code: str, folder: Path, request: str, closed: list[Path]) -> str:
    """One session of an agent on a folder; what it told the person. The service's failures are tried again from the same folder."""
    before = run / "before" / f"{tag}"
    if before.exists():    # stopped in the middle earlier
        shutil.move(folder, run / "before" / f"{tag}-interrupted-{time.strftime('%H%M%S')}")
        shutil.copytree(before, folder)
    else:
        shutil.copytree(folder, before)
    for attempt in range(60):
        log = run / "logs" / f"{tag}.{attempt}.jsonl"
        told = session(folder, request, log, WORKER, LIMIT, wall(run, code, closed), 660)
        with WRITING, (run / "sessions.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"tag": tag, "attempt": attempt, "at": time.strftime("%H:%M"), **told}) + "\n")
        if not told["failed"]:
            ends = [json.loads(line) for line in log.read_text(errors="replace").splitlines() if line.startswith("{")]
            return next((d.get("result") or "" for d in reversed(ends) if d.get("type") == "result"), "") or "(It stopped without a message.)"
        shutil.move(folder, run / "before" / f"{tag}-failed-{attempt}")
        shutil.copytree(before, folder)
        time.sleep(300)
    raise RuntimeError(f"{tag}: the service failed for five hours")


def look(run: Path, case: dict, said: list[dict], folder: Path, report: str, tag: str) -> str:
    """What the person says after looking at a copy of the folder."""
    copy = run / "looks" / tag
    if not copy.exists():
        shutil.copytree(folder, copy)
    before = "".join(f"\nAfter session {s['after']} you said: \"{s['says']}\"" for s in said if s["says"]) or "\nYou haven't said anything since."
    return ask_json(PERSON_LOOKS.format(**{k: case[k] for k in ("who", "situation", "private", "instruction")}, said=before, report=report[:4000]), PERSON, copy, "Read,Bash",
                    wall(run, f"person-{tag}", [run / "before", run / "work"]), needs=("says",))["says"].strip()


def chain(run: Path, esoi: Path, name: str, arm: str) -> None:
    """Six sessions of one arm on one case, the person speaking after each. The folder's name tells nobody the arm."""
    case = json.loads((run / "sealed" / f"{name}.json").read_text(encoding="utf-8"))
    code = f"{name}-" + hashlib.sha256(f"{name}{arm}carry".encode()).hexdigest()[:4]
    folder, talk = run / "work" / code, run / "said" / f"{name}-{arm}.json"
    if not folder.exists():
        folder.mkdir(parents=True)
        for file, text in case["files"].items():
            (folder / Path(file).name).write_text(text, encoding="utf-8")
    talk.parent.mkdir(exist_ok=True)
    said = json.loads(talk.read_text(encoding="utf-8")) if talk.exists() else []
    added = {"alone": "", "again": "", "esoi": f"\n\nKeep using ESOI: its skill is {esoi}/skill/evolvable-structure/SKILL.md, its documents are in {esoi}/docs, and its command is {esoi}/bin/esoi.",
             "advice": "\n\nFollow this advice:\n\n" + (HERE / "ADVICE.md").read_text(encoding="utf-8")}[arm]
    for n in range(sum(s["kind"] == "look" for s in said) + 1, SESSIONS + 1):
        if n == 4 and not any(s["kind"] == "change" for s in said):
            said.append({"after": 3, "kind": "change", "says": case["changes"][0]["says"]})
        tag = f"{name}-{arm}-{n}"
        kept, told = run / "kept" / name / arm / str(n), run / "told" / f"{tag}.txt"
        if not kept.exists():
            report = work_once(run, tag, code, folder, words(case, said, added), [run / "before", run / "looks", run / "said", run / "told", *([] if arm == "esoi" else [esoi])])
            told.parent.mkdir(exist_ok=True)
            told.write_text(report, encoding="utf-8")
            shutil.copytree(folder, kept)
        said.append({"after": n, "kind": "look", "says": look(run, case, said, folder, told.read_text(encoding="utf-8"), f"{code}-{n}")})
        talk.write_text(json.dumps(said, indent=1, ensure_ascii=False), encoding="utf-8")


def successor(run: Path, esoi: Path, name: str, arm: str, how: str) -> None:
    """Session 7 on a copy of the folder after session 6: whole, bare (without what only supports the work) or unsolved (without only what describes its solutions), with the second change and no guidance."""
    case, start = json.loads((run / "sealed" / f"{name}.json").read_text(encoding="utf-8")), run / "kept" / name / arm / "6"
    marks, tag = run / "marked" / f"{name}-{arm}.json", f"{name}-{arm}-{how}-7"
    code = f"{name}-" + hashlib.sha256(f"{tag}carry".encode()).hexdigest()[:4]
    kept, folder = run / "kept" / name / arm / f"7-{how}", run / "work" / code
    if kept.exists():
        return
    found = json.loads(marks.read_text(encoding="utf-8"))
    without = {"whole": [], "bare": found["supporting"], "unsolved": [p.split(":")[0].strip() for p in found["describes_solutions"]]}[how]
    if how != "whole" and not without:
        return    # nothing to take away, so nothing to compare
    if not folder.exists():
        out = {str(Path(p)) for p in without} | ({".git", ".esoi_cache"} if how != "whole" else set())
        shutil.copytree(start, folder, ignore=lambda at, names: [n for n in names if str((Path(at) / n).relative_to(start)) in out])
    said = [s for s in json.loads((run / "said" / f"{name}-{arm}.json").read_text(encoding="utf-8"))] + [{"after": 6, "kind": "change", "says": case["changes"][1]["says"]}]
    report = work_once(run, tag, code, folder, words(case, said, ""), [run / "before", run / "looks", run / "said", run / "told", run / "marked", esoi])
    (run / "told" / f"{tag}.txt").write_text(report, encoding="utf-8")
    shutil.copytree(folder, kept)
    after = look(run, case, said, folder, report, code)
    (run / "said" / f"{tag}.json").write_text(json.dumps({"says": after}, ensure_ascii=False), encoding="utf-8")


def mark(run: Path, name: str, arm: str) -> None:
    """Which files only support the work, by an agent that sees a copy without knowing the arm."""
    out, copy = run / "marked" / f"{name}-{arm}.json", run / "looks" / ("marked-" + hashlib.sha256(f"{name}{arm}".encode()).hexdigest()[:6])
    out.parent.mkdir(exist_ok=True)
    if out.exists():
        return
    if not copy.exists():
        shutil.copytree(run / "kept" / name / arm / "6", copy)
    case = json.loads((run / "sealed" / f"{name}.json").read_text(encoding="utf-8"))
    out.write_text(json.dumps(ask_json(SUPPORTING.format(instruction=case["instruction"]), PERSON, copy, "Read,Bash", wall(run, f"mark-{name}-{arm}", [run / "before", run / "work"]), needs=("supporting", "describes_solutions", "guidance_copied_in")), indent=1), encoding="utf-8")


def choice(run: Path, esoi: Path, name: str, who: str) -> None:
    """One chooser says what comes next from the same folder; the same kind of agent carries it out, and another goes on."""
    case, said = (json.loads((run / at).read_text(encoding="utf-8")) for at in (f"sealed/{name}.json", f"said/{name}-alone.json"))
    said, start = [s for s in said if s["after"] <= 2], run / "kept" / name / "alone" / "3"    # a quiet moment: what was said is already answered
    code, chosen = f"{name}-" + hashlib.sha256(f"{name}{who}choice".encode()).hexdigest()[:4], run / "chosen" / f"{name}-{who}.json"
    asked, folder = words(case, said, "").split("\n\nContinue.")[0], run / "work" / code
    chosen.parent.mkdir(exist_ok=True)
    shut = [run / d for d in ("before", "looks", "said", "told", "marked", "chosen", "answers")]
    if not chosen.exists():
        look_at = run / "looks" / f"choose-{code}"
        if not look_at.exists():
            shutil.copytree(start, look_at)
        added = {"alone": "", "esoi": f"\nUse ESOI to decide: its skill is {esoi}/skill/evolvable-structure/SKILL.md, its documents are in {esoi}/docs, and its command is {esoi}/bin/esoi.", "advice": "\nFollow this advice:\n\n" + (HERE / "ADVICE.md").read_text(encoding="utf-8"), "reader": f"\nYou also know what the person hasn't told anybody:\n{case['private']}"}[who]
        found = ask_json(CHOOSE.format(words=asked, added=added), WORKER, look_at, "Read,Bash", wall(run, f"choose-{code}", [run / d for d in ("before", "work", "said", "told", "marked", "chosen", "answers")] + ([] if who == "esoi" else [esoi])), 600, needs=("next",))
        chosen.write_text(json.dumps(found, indent=1, ensure_ascii=False), encoding="utf-8")
    if not folder.exists():
        shutil.copytree(start, folder)
    if who == "advice":
        return    # only its choice is wanted
    for n, extra in ((1, "\n\nIn this session do this, or what you can to get it done: " + json.loads(chosen.read_text(encoding="utf-8"))["next"][0]["do"]), (2, "")):
        kept = run / "kept" / name / f"choice-{who}" / str(n)
        if not kept.exists():
            report = work_once(run, f"{name}-choice_{who}-{n}", code, folder, words(case, said, extra), [*shut, esoi])
            (run / "told" / f"{name}-choice_{who}-{n}.txt").write_text(report, encoding="utf-8")
            shutil.copytree(folder, kept)


def together(jobs: list, workers: int) -> None:
    """All jobs, some at a time; one that breaks is told at once and stops nothing else."""
    with ThreadPoolExecutor(workers) as pool:
        for job, done in [(j, pool.submit(j[0], *j[1:])) for j in jobs]:
            if done.exception():
                print([str(x)[:40] for x in job[2:]], repr(done.exception())[:300], flush=True)


if __name__ == "__main__":
    what, run = sys.argv[1], Path(sys.argv[2]).resolve()
    if what == "cases":
        cases(run)
    else:
        esoi, workers, names = Path(sys.argv[3]).resolve(), int(sys.argv[4]), sys.argv[5:]
        plan, draw = json.loads((HERE / "cases.json").read_text(encoding="utf-8")), random.Random(20261224)
        if what == "chains":
            jobs = [(chain, run, esoi, n, arm) for n in names for arm in draw.sample(["alone", "esoi"], 2) + (["advice"] if n in plan["advice"] else []) + (["again"] if n in plan["again"] else [])]
            together(jobs, workers)
        elif what == "choices":
            together([(choice, run, esoi, n, who) for n in names for who in ("alone", "esoi", "advice", "reader")], workers)
        else:
            pairs = [(n, arm) for n in names for arm in ("alone", "esoi") if (run / "kept" / n / arm / "6").exists()]
            together([(mark, run, n, arm) for n, arm in pairs], workers)
            together([(successor, run, esoi, n, arm, how) for n, arm in pairs for how in ("whole", "bare", "unsolved")], workers)
