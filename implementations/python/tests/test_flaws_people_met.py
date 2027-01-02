"""What people met who tried ESOI for a task of their own, tried again as they did it. Each test is the `recheck` of the finding it is named after (`evaluation/components/would_they_use_it/rounds/`)."""
import datetime
import os
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

from esoi import __main__ as cli
from esoi.optimization.leaderboard import noted_by_hand
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry.tables import read_csv
from esoi.understanding.solution_consideration import knowledge, look_again

TODAY = datetime.date.today()


@pytest.fixture
def esoi(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(line, code=0):
        capsys.readouterr()
        assert cli.main(shlex.split(line)) == code, capsys.readouterr()
        said = capsys.readouterr()
        return said.out + said.err
    run.first = run("init")
    run.root = tmp_path
    return run


def comes(esoi, day, then):
    """What was set for ``day`` was set for ``then``."""
    path = esoi.root / "esoi" / "knowledge.csv"
    path.write_text(path.read_text(encoding="utf-8").replace(day, then).replace(f",{TODAY},", ",2026-01-01,"), encoding="utf-8")


def day_to_look(esoi, solution):
    return str(noted_by_hand.day_to_look(config_module.load(esoi.root), solution) or "")


@pytest.fixture
def light(esoi):
    """Joon's: one decision about the lighting of two levels, done once, with one day."""
    esoi('intent add "Release the game" --vision "The game is out by the end of April" --owner Joon --by person --apply')
    esoi('new solution light "Make levels 5 and 6 look right without spending 15 days" --apply')
    for way in ("Put the old lighting back", "Fix the new lighting"):
        esoi(f'new implementation light "{way}" --apply')
    return esoi


@pytest.fixture
def style(esoi):
    """Samira's: three styles for her hair, a time and whether it holds."""
    esoi('intent add wedding --vision "My hair holds the whole day" --apply')
    esoi('new solution pick-a-style "Pick a style" --apply')
    for way in ("Braid", "Paper fold updo"):
        esoi(f'new implementation pick-a-style "{way}" --apply')
    return esoi


@pytest.fixture
def sell(esoi):
    """Tove's: cakes to sell beside a job, and what an hour brings."""
    esoi('intent add cakes --vision "My cakes pay for a holiday" --apply')
    esoi('new solution earn-per-hour "Sell where an hour brings most" --apply')
    for way in ("Market stall", "Orders for parties"):
        esoi(f'new implementation earn-per-hour "{way}" --apply')
    return esoi


def test_dana_a_a_name_that_begins_with_new_breaks_nothing(esoi):
    esoi('intent add new-companies-stay --vision "New companies stay" --apply')
    esoi('new solution new-companies-call "Call them" --apply')
    assert "edit" not in esoi("check") and "New companies stay" in (esoi.root / "esoi" / "README.md").read_text(encoding="utf-8")


def test_dana_c_a_day_is_never_replaced_without_a_word(light):
    light('answer light "how often: every week" --look 2990-02-05 --apply')
    assert day_to_look(light, "light") == "2990-02-05"
    light('answer light "how often: every month" --apply')
    light('answer light "how often: once with each new company until 22 January 2990. Look again on 1 March 2990" --apply')
    assert day_to_look(light, "light") == "2990-02-05" and noted_by_hand.answers(config_module.load(light.root), "light")["often"] == "every month"
    assert "in place of “2990-02-05”" in light("answer light --look 2990-03-01 --apply")
    assert "in place of 2990-03-01" in light("override light --implementation 'Fix the new lighting' --why cheaper --look 2990-04-01 --by Joon --apply")


def test_ifeoma_a_nothing_promises_a_reminder_and_the_day_comes_with_nothing_noted(light):
    said = light("answer light 'how often: once' --look 2990-02-05 --apply")
    assert "when you type `esoi next` on 5 February 2990 or later" in said and "Nothing reaches you by itself" in said and "remind" not in said
    comes(light, "2990-02-05", str(TODAY))
    assert light("next").startswith(f"{TODAY}, the day set to look again, has come") and "has come" in light("check")
    package = Path(cli.__file__).parent      # nor does a page or the program say so anywhere
    assert not [p for p in (*package.rglob("*.py"), *(package.parents[2] / "docs" / "how-to").glob("*.md")) if "reminds you on" in p.read_text(encoding="utf-8") or "To be reminded" in p.read_text(encoding="utf-8")]


def test_joon_a_once_decided_with_a_day_the_first_thing_said_is_to_go_and_do_it(light):
    light("override light --implementation 'Put the old lighting back' --why cheaper --look 2990-02-05 --by Joon --apply")
    said = light("next")
    assert said.startswith("Nothing until 2990-02-05: go and do it") and "What gets in the way" not in said
    assert "gets in the way" in light("next --all") or "problem" in light("next --all")


def test_joon_b_the_files_are_named_before_they_are_made(esoi):
    said = esoi.first
    esoi('intent add game --vision "It is out" --apply')
    esoi('new solution light "Make it look right" --apply')
    esoi('answer light "how often: once" --apply')
    for path in (esoi.root / "esoi").iterdir():
        assert path.name in ("README.md", "COMPONENTS.md", "SPECS.md", "intent.csv") or path.stem in said, path.name


def test_joon_c_on_the_day_the_first_command_notes_how_it_went(light):
    light("answer light --look 2990-02-05 --apply")
    comes(light, "2990-02-05", str(TODAY))
    first = next(line.strip() for line in light("next").splitlines() if line.startswith("  esoi "))
    assert first.startswith("esoi attest light ")
    assert "Noted put-the-old-lighting-back" in light(first[5:].replace(" NAME", " put-the-old-lighting-back").replace("RESULT", "pass") + " --higher-is-better")


def test_joon_d_deciding_closes_the_earlier_day(light):
    light("answer light 'how often: once' --look 2990-01-10 --apply")
    assert "2990-01-10" in light("override light --implementation 'Put the old lighting back' --why cheaper --by Joon --apply")
    assert day_to_look(light, "light") == "" and not look_again.passed(config_module.load(light.root), on=datetime.date(2990, 1, 11))


def test_joon_e_no_metric_is_named_where_none_chose(light):
    light("override light --implementation 'Put the old lighting back' --why cheaper --by Joon --apply")
    kept = [row["claim"] for row in read_csv(light.root / "esoi" / "knowledge.csv") if row["kind"] == "override"]
    assert len(kept) == 1 and "selected put-the-old-lighting-back: cheaper" in kept[0] and "metric" not in kept[0] + light("knowledge list")
    light("override light --implementation 'Fix the new lighting' --why nicer --by Joon --apply")
    assert "selected fix-the-new-lighting over put-the-old-lighting-back: nicer" in light("knowledge list")
    old = knowledge.event_of({"kind": "override", "claim": "owner override on light: selected a over the metric choice: near @ 2026-01-01"})
    from esoi.optimization.leaderboard.selected_implementation import held_overrides
    assert old[0] == "override" and held_overrides([{"kind": "override", "claim": "owner override on light: selected a over the metric choice: near @ 2026-01-01"}])["light"]["why"] == "near"


def test_samira_c_a_line_in_words_is_never_compared_in_silence(style):
    style('new metric pick-a-style "Minutes it takes" --lower-is-better --apply')
    style('answer pick-a-style "must not happen: more than 45 minutes on the day" --apply')
    style("attest pick-a-style Braid --result 40 --nothing-crossed")
    said = style("attest pick-a-style 'Paper fold updo' --result 58 --nothing-crossed")
    assert "Not compared with these numbers: “more than 45 minutes on the day”" in said and "limit=NUMBER" in said and "limit=45" not in said


def test_samira_d_two_signs_ask_which_one_decides_and_the_comparison_names_what_it_ranks_by(style):
    said = style('new metric pick-a-style "Minutes it takes, and does it hold until evening" --lower-is-better --apply')
    assert "One sign ranks the ways" in said and "which one decides" in said
    style("attest pick-a-style Braid --result 40 --reason 'held all day'")
    style("attest pick-a-style 'Paper fold updo' --result 30 --reason 'fell apart at noon'")
    said = style("select --promote pick-a-style")
    assert "Ranked by the number noted with each result and nothing else" in said and "fell apart at noon" in said
    style('specs set metric-pick-a-style purpose "Minutes it takes (lower is better)" --by person')      # the commands it offered
    style('answer pick-a-style "must not happen: it falls apart before evening" --apply')
    assert "one of the ways" not in style("attest pick-a-style 'Paper fold updo' --result 30 --reason 'fell apart at noon' --crossed 'fell apart'")
    assert "paper-fold-updo crossed a line" in style("select --promote pick-a-style")


def test_samira_e_a_day_without_a_year_is_kept_and_the_form_is_shown(style):
    said = style('answer pick-a-style "how often: I look on Sunday 10 January" --apply')
    assert "Your words are kept" in said and "--look YYYY-MM-DD" in said and day_to_look(style, "pick-a-style") == ""


def test_tove_a_a_line_about_hours_is_never_offered_as_a_limit_on_money(sell):
    sell('new metric earn-per-hour "Kroner for an hour of work" --higher-is-better --apply')
    sell('answer earn-per-hour "must not happen: selling against the food rules, more than 10 hours a week, or trouble with my job" --by ai --apply')
    for way, result in (("Market stall", 90), ("Orders for parties", 140)):
        sell(f"attest earn-per-hour '{way}' --result {result} --nothing-crossed")
    said = sell("select --promote earn-per-hour") + sell("next")
    assert "limit=10" not in said and "at least 10" not in said and "more than 10 hours a week" in said and "[limit=NUMBER]" in said


@pytest.mark.parametrize("by", ["", " --by ai", " --person Tove"])
def test_tove_b_what_an_ai_writes_is_never_in_the_persons_own_words(sell, monkeypatch, by):
    monkeypatch.setenv("AI_AGENT", "1")
    sell(f'answer earn-per-hour "must not happen: trouble with my job" --apply{by}')
    source, = (row["source"] for row in read_csv(sell.root / "esoi" / "knowledge.csv") if "trouble" in row["claim"])
    assert "own words" not in source and source == "written down by an AI agent" + (" for Tove" if "Tove" in by else "")


def test_tove_c_a_day_leaves_how_often_as_it_is(sell):
    sell('answer earn-per-hour "how often: twice a week" --apply')
    sell('answer earn-per-hour "how often: 2990-01-31" --apply')
    assert noted_by_hand.answers(config_module.load(sell.root), "earn-per-hour")["often"] == "twice a week" and day_to_look(sell, "earn-per-hour") == "2990-01-31"


def test_tove_d_a_cut_list_says_how_many_there_are(sell):
    for n in range(9):
        said = sell(f"attest earn-per-hour 'Market stall' --result {90 + n} --higher-is-better")
    assert "9 results: the last 6: 93, 94, 95, 96, 97, 98" in said


def test_results_noted_before_a_direction_was_asked_for_are_shown_and_ranked_once_it_is_said(sell):
    sell('new metric earn-per-hour "Share of days that paid" --higher-is-better --apply')
    for way, result in (("Market stall", "8/10"), ("Orders for parties", "3/10")):
        sell(f"attest earn-per-hour '{way}' --result {result}")
    sell('specs set metric-earn-per-hour purpose "Share of days that paid" --by person')      # as an earlier version wrote it
    said = sell("select --promote earn-per-hour")
    assert "which way is better isn't known yet" in said and "80%" in said and "is ahead" not in said
    sell("new metric earn-per-hour --higher-is-better --apply")
    assert "market-stall has the better average so far" in sell("select --promote earn-per-hour")


def test_marek_3_whoever_adds_a_way_reads_that_a_treatment_is_not_tried_against_something(esoi):
    esoi('intent add heart --vision "I am well" --apply')
    assert noted_by_hand.NOT_AGAINST in esoi('new solution evening-tablets "I take every evening heart tablet" --apply')


ON_A_PAGE = {      # what somebody looked for on a page and didn't find: where it stands now
    "nadira-a": ("how-to/apply-by-hand.md", ("### Ask those who have done it", "at least one who gave it up")),
    "nadira-b": ("how-to/apply-by-hand.md", ("10 of 100 with one way, 25 of 100 with the other",)),
    "nadira-c": ("how-to/apply-by-hand.md", ("guests book in one week and come in another", "Those who came can't tell you about those who stayed away")),
    "nadira-d": ("how-to/apply-by-hand.md", ("Would your rule throw out a good way?", "would a way as good as I hope pass this")),
    "tomasz-a": ("how-to/apply-by-hand.md", ("count the classes and not the people", "A class that got it together counts as one")),
    "tomasz-b": ("how-to/apply-by-hand.md", ("[on different topics](#when-you-cant-measure-within-the-hour) where something is learned", "and swap at the next topic")),
    "tomasz-c": ("../README.md", ("we take back the claim for such work", "cost 20% more", "By the rule set beforehand that is harm (p = 0.046)")),
    "tomasz-d": ("../research/open-ended-progress/report.md", ("(a tie counts half)", "p = 0.060")),
    "greta-a": ("how-to/apply-by-hand.md", ("A vote shows what people accept, and not what works", "what holds when no way gets enough")),
    "greta-b": ("how-to/apply-by-hand.md", ("The group says what must not happen", "and no veto")),
    "greta-c": ("how-to/apply-by-hand.md", ("Hear everyone once before the meeting",)),
    "greta-d": ("how-to/apply-by-hand.md", ("If a group chooses, [bring them all](#when-a-group-decides)", "**Bring every idea**")),
    "greta-e": ("how-to/apply-by-hand.md", ("cantr_governance_proposals.md", "[Start with one team](start-with-one-team.md)")),
    "greta-f": ("how-to/apply-by-hand.md", ("The longer form is for a project with many parts", "somebody who is against it, and yourself a year from now")),
    "oluwa-a": ("how-to/apply-by-hand.md", ("If I know what to do and am not doing it, or if it happens once and can be undone, say so and help me do the first twenty minutes instead",)),
    "oluwa-b": ("how-to/apply-by-hand.md", ("[If they can't fully say or decide](#when-somebody-cant-fully-say-or-decide)", "Who may decide for them")),
    "oluwa-c": ("how-to/apply-by-hand.md", ("it is a rule for deciding and no proof", "don't keep a tally that decides nothing")),
    "oluwa-d": ("../README.md", ("those who used the program", "The paper pages don't need it")),
    "dana-e": ("how-to/choose-what-comes-first.md", ("If it is marked done, ask whether it worked", "When much was done and little changed", "go on to [the seven lines]")),
    "ruben-a": ("how-to/choose-what-comes-first.md", ("they can have different answers", "**In which order?**", "**Which is worth most of your time?**")),
    "ruben-b": ("how-to/choose-what-comes-first.md", ("how sure you are of that and the cheapest look that would tell", "| How sure, and the cheapest look |")),
    "ruben-f": ("../README.md", ("ESOI doesn't check whether what you write down is true",)),
    "ruben-g": ("how-to/choose-what-comes-first.md", ("This page hasn't been tested; with the longer guide it is drawn from, an AI did no better than without it. There are two questions",)),
    "ifeoma-d": ("how-to/apply-by-hand.md", ("whether I get the licence is the licensing board's", "Pay nobody before you have in writing")),
    "samira-b": ("how-to/apply-by-hand.md", ("one that isn't good enough yet but can be by the day stays",)),
    "samira-f": ("how-to/apply-by-hand.md", ("Name a safe way to fall back on",)),
    "rosa-a": ("how-to/apply-by-hand.md", ("There is one exam, within about two months.** Don't compare ways to study", "For one exam soon, see [the list at the top](#when-to-skip-this)")),
    "rosa-b": ("how-to/apply-by-hand.md", ("say each answer before you turn the card: an answer you have just read feels known",)),
    "kaya-a": ("how-to/stop-using-esoi.md", ("takes out a line, not the words", "Delete `esoi/interactions/`", "Git keeps every old version", "Nothing here reaches other copies")),
    "kaya-b": ("how-to/apply-by-hand.md", ("It goes to the company that runs the AI", "do on paper what mustn't leave you")),
    "kaya-b2": ("../SECURITY.md", ("What you paste to an AI goes to the company that runs it",)),
    "kaya-c": ("how-to/choose-what-comes-first.md", ("They decide what is told, written down or passed on; some of it isn't yours to collect",)),
    "kaya-d": ("how-to/choose-what-comes-first.md", ("A group gets your page as a proposal, with nothing crossed out before", "It goes to the company that runs the AI")),
    "nadia-c": ("how-to/choose-what-comes-first.md", ("what stops somebody altogether isn't little because they are few", "what is half done at the end counts as not done")),
    "nadia-d": ("how-to/choose-what-comes-first.md", ("When this and step 5 need the same days, this gets them", "**Tell those who wait** until when")),
    "nadia-i": ("how-to/judge-a-screen.md", ("works by keyboard, where the focus goes, or what a screen reader calls each part",)),
    "rosa-e": ("../README.md", ("[when to skip them](docs/how-to/apply-by-hand.md#when-to-skip-this)",)),
    "tove-e": ("how-to/apply-by-hand.md", ("Set an alarm on your phone for the day you look: nothing else here reminds you",)),
    "tove-f": ("how-to/apply-by-hand.md", ("an earlier sign that comes more often (who asks for the price, not who buys)",)),
    "priya-d": ("how-to/choose-what-comes-first.md", ("who carries it", "ask whether it worked")),
}


@pytest.mark.parametrize("finding", ON_A_PAGE)
def test_the_page_says_what_was_missing(finding):
    name, passages = ON_A_PAGE[finding]
    page = (Path(cli.__file__).parents[3] / "docs" / name).read_text(encoding="utf-8")
    assert not [passage for passage in passages if passage not in page]


def test_tomasz_e_one_number_from_each_way_is_never_the_same_every_time(sell):
    for way, result, topic in (("Market stall", "19.5", "topic 1"), ("Orders for parties", "14.5", "topic 1"), ("Market stall", "18", "topic 2")):
        said = sell(f"attest earn-per-hour '{way}' --result {result} --where '{topic}' --higher-is-better")
    assert "each way gave the same number" not in said and "can't tell yet" in said


def test_tomasz_f_after_that_names_a_question_that_is_still_open(sell):
    sell('answer earn-per-hour "must not happen: a pupil is shamed" --apply')
    said = sell("next earn-per-hour")
    assert "After that: What must not happen" not in said and ("Before you try it: Who" not in said or "After that: How often" in said), said


def test_nadira_f_every_count_is_said_to_be_read_the_same_way(sell):
    sell("attest earn-per-hour 'Market stall' --result 3/12 --higher-is-better --each-separate")
    said = sell("attest earn-per-hour 'Orders for parties' --result 5/40 --each-separate")
    assert "5/40 is 40 separate answers, as noted, and 1 other result in the same way" in said, said


def test_a_project_of_one_file_passes_its_own_check_and_an_empty_case_file_is_no_result(tmp_path):
    def esoi(*args):
        done = subprocess.run([sys.executable, "-m", "esoi", *args], cwd=tmp_path, capture_output=True, text=True, env={**os.environ, "CLAUDECODE": ""})
        return done.returncode, done.stdout + done.stderr
    (tmp_path / "split.py").write_text('from esoi import implementation, solution\n\n\n@solution("split-it")\ndef split(typed: str) -> str:\n    """Split a text."""\n\n\n'
                                       '@implementation("split-it", name="by-words")\ndef by_words(typed):\n    return typed.split()[0]\n', encoding="utf-8")
    subprocess.run(["git", "init", "-q", "."], cwd=tmp_path, check=True)
    assert esoi("init")[0] == 0
    (tmp_path / "esoi.toml").write_text('code_paths = ["split.py"]\n' + (tmp_path / "esoi.toml").read_text(encoding="utf-8"), encoding="utf-8")
    esoi("intent", "add", "right-door", "--vision", "Every parcel goes to the right door", "--by", "ai", "--apply")
    esoi("specs", "sync")
    assert esoi("new", "metric", "split-it", "Share split right", "--apply")[0] == 0
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@b.c", "commit", "-qm", "x"], cwd=tmp_path, check=True)
    assert "package,core,split.py" in (tmp_path / "esoi/components.csv").read_text(encoding="utf-8")
    code, said = esoi("check")
    assert code == 0, said
    esoi("run", "--stale", "--all")
    with open(tmp_path / "evaluation/components/split_it/score.py", "a", encoding="utf-8") as file:
        file.write("\n\ndef load_cases():\n    return []\n")
    code, said = esoi("run", "--stale", "--all")
    assert code == 1 and "has no cases" in said and "Traceback" not in said, said
    code, said = esoi("leaderboard")
    assert code == 0 and "Traceback" not in said, said
