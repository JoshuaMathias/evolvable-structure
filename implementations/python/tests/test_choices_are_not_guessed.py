"""Choosing from a numbered list and saying how it went: no answer is read as something else than was meant, and what isn't plain is asked about.

Both tables were written before the code that reads. Each line has what somebody typed, what they meant, the reason or the words that belong to it, and whether it is so plain that asking would be a nuisance."""
import pytest

from esoi.optimization.leaderboard import closed_answers

ASKED = ""
LIST = ["Drip bottles", "Ask a neighbour to water", "Give them away"]
CHOSEN = [
    # a number, with or without a reason
    ("2", "2", "", True), ("2.", "2", "", True), (" 2 ", "2", "", True), ("(2)", "2", "", True), ("2)", "2", "", True), ("#2", "2", "", True), ("two", "2", "", True), ("number 2", "2", "", True), ("option 2", "2", "", True), ("Number two", "2", "", True), ("nr. 2", "2", "", True),
    ("2, because I can start tonight", "2", "I can start tonight", True), ("2 because its cheap", "2", "its cheap", True), ("2 i guess", "2", "i guess", True), ("2, its the sun", "2", "its the sun", True), ("2 its cheap", "2", "its cheap", True), ("2: cheap", "2", "cheap", True),
    ("2 - its cheap", "2", "its cheap", True), ("option 2, its cheap", "2", "its cheap", True), ("the second", "2", "", True), ("the second one", "2", "", True), ("the 2nd", "2", "", True), ("second, its cheap", "2", "its cheap", True), ("the second, its cheap", "2", "its cheap", True), ("3, since I asked already", "3", "I asked already", True),
    ("i choose 2", "2", "", True), ("2 please", "2", "please", True), ("2 I think", "2", "I think", True), ("2 as it is near", "2", "it is near", True),
    # the words of one of them
    ("Drip bottles", "1", "", True), ("the drip bottles", "1", "", True), ("drip bottles, cheap", "1", "cheap", True), ("the drip bottles because there cheap", "1", "there cheap", True), ("give them away", "3", "", True),
    # several
    ("1, 3", "1,3", "", True), ("1 and 3", "1,3", "", True), ("both 1 and 2", "1,2", "", True), ("1 & 2", "1,2", "", True),
    # they don't know
    ("don't know", "unknown", "", True), ("dont know", "unknown", "", True), ("i dont know", "unknown", "", True), ("idk", "unknown", "", True), ("no idea", "unknown", "", True), ("?", "unknown", "", True), ("dunno", "unknown", "", True), ("dont knwo", "unknown", "", True), ("not sure", "unknown", "", True),
    # what can mean something else
    ("1 or 2", "one of them", "", False), ("not 1", "2 or 3", "", False), ("2. no wait 3", "3", "", False), ("2 but only if its cheap", "2, on a condition", "", False), ("none of these", "none", "", False), ("what do you think?", "nothing yet", "", False), ("4", "none", "", False), ("0", "none", "", False),
    ("2 glasses of water a day", "something new", "", False), ("3 walks a week", "something new", "", False), ("2, 3 times a week", "2", "3 times a week", False), ("2.5 km run", "something new", "", False), ("2-3 bottles each", "something new", "", False), ("10 minutes earlier", "something new", "", False),
    ("Walk after dinner", "something new", "", False), ("the cheap one", "1", "", False), ("drip bottles no way", "not 1", "", False), ("not the drip bottles", "not 1", "", False), ("drip bottles, no", "not 1", "", False), ("2, not 1", "2", "", False), ("no 2", "not 2", "", False), ("2?", "2, asking", "", False),
    ("two walks a day", "something new", "", False), ("second hand bottles", "something new", "", False), ("yes", "nothing", "", False), ("2, or 3", "2 or 3", "", False), ("maybe 2", "2, unsure", "", False), ("2 because its cheap, no the first one", "1", "", False), ("2 on monday, 1 on tuesday", "both", "", False),
    ("drip bottles and give them away", "1,3", "", False), ("neither", "none", "", False), ("whatever", "nothing", "", False), ("2nd hand pots", "something new", "", False), ("the first thing in the morning walk", "something new", "", False), ("1, wait, 2", "2", "", False), ("2 instead of 1", "2", "", False),
]
WENT = [
    # the numbers of the list: 1 well, 2 not, 3 in between, 4 something was counted
    ("1", "pass", "", True), ("2", "fail", "", True), ("3", "in-between", "", True), ("4", "counted", "", True), ("2, its the sun", "fail", "its the sun", True), ("2 its the sun", "fail", "its the sun", True), ("1, they ate all of it", "pass", "they ate all of it", True), ("number 2", "fail", "", True), ("3 i guess", "in-between", "i guess", True),
    ("the second", "fail", "", True), ("it went well", "pass", "", True), ("It didn't go well.", "fail", "", True), ("it didnt go well", "fail", "", True), ("it didnt work", "fail", "", True), ("In between", "in-between", "", True), ("it worked", "pass", "", True), ("it worked!", "pass", "", True), ("it went well, they ate all of it", "pass", "", False), ("it went well, one cried", "in between", "", False),
    ("8/10", "8/10", "", True), ("8 out of 10", "8/10", "", True), ("45", "45", "", True), ("80%", "80%", "", True), ("€900", "€900", "", True), ("1200", "1200", "", True), ("12.5", "12.5", "", True),
    ("dont know", "unknown", "", True), ("idk", "unknown", "", True), ("no idea", "unknown", "", True), ("?", "unknown", "", True), ("i dont know", "unknown", "", True),
    # what can mean something else
    ("it was ok, 10 min late", "in between", "", False), ("it worked badly, one cried", "in between", "", False), ("yes and no", "in between", "", False), ("good", "pass", "", False), ("meh", "in between", "", False), ("it worked, but two left", "in between", "", False), ("not bad", "pass", "", False), ("it worked, not", "fail", "", False),
    ("it worked, 45 minutes", "45", "", False), ("1 of them died", "fail", "", False), ("2 came", "2", "", False), ("4 came", "4", "", False), ("€1.200", "1200 or 1.2", "", False), ("1,200", "1200 or 1.2", "", False), ("1 or 2", "unsure", "", False), ("2 but it was my fault", "unclear", "", False), ("5", "5", "", True), ("3, no 2", "fail", "", False),
    ("34 min", "34", "", False), ("yes", "pass", "", False), ("no", "fail", "", False), ("fine i think", "pass", "", False), ("1 died", "fail", "", False), ("nobody came", "fail", "", False), ("it went well for the others", "fail", "", False), ("2 minutes", "2", "", False),
]


def names(table):
    return [said for said, *_ in table]


def test_the_tables_are_large_enough():
    assert len(set(names(CHOSEN))) == len(CHOSEN) >= 40 and len(set(names(WENT))) == len(WENT) >= 30


@pytest.mark.parametrize("said, meant, why, plain", CHOSEN, ids=names(CHOSEN))
def test_a_choice_is_read_rightly_or_asked_about(said, meant, why, plain):
    found = closed_answers.pick(said, LIST)
    read = found.meaning
    assert read in (ASKED, meant) and (read == meant or not plain), (read, meant)
    assert found.why == (why if read else ""), found


@pytest.mark.parametrize("said, meant, words, plain", WENT, ids=names(WENT))
def test_how_it_went_is_read_rightly_or_asked_about(said, meant, words, plain):
    found = closed_answers.how_it_went(said)
    assert found.meaning in (ASKED, meant) and (found.meaning == meant or not plain), (found, meant)
    assert found.why == (words if found.meaning else ""), found


def test_how_many_are_asked():
    for table, read in ((CHOSEN, lambda said: closed_answers.pick(said, LIST)), (WENT, closed_answers.how_it_went)):
        asked = [said for said, *_ in table if read(said).meaning == ASKED]
        assert asked == [said for said, *_, plain in table if not plain]
