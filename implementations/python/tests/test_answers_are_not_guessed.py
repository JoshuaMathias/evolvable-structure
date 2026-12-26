"""No answer is read wrongly: ESOI has no model, so it takes an answer only when all of it fits a small form that can't be mistaken, and asks about every other one.

``TABLE`` was written before the code that reads. Each line has the question, what somebody answered, what they meant, and whether it is so plain that asking would be a nuisance."""
import pytest

from esoi.optimization.leaderboard import closed_answers

ASKED = ""
DAY, WEEK = 1.0, 7.0
TABLE = [
    # how often it can be tried: (kind, days between two tries, the day to look)
    ("often", "once", "once", True), ("often", "Only once.", "once", True), ("often", "one time", "once", True), ("often", "every day", "every 1", True), ("often", "daily", "every 1", True),
    ("often", "every 3 days", "every 3", True), ("often", "every three days", "every 3", True), ("often", "twice a week", "every 3.5", True), ("often", "every Tuesday", "every 7", True),
    ("often", "once a month", "every 30", True), ("often", "seven times a week", "every 1", True), ("often", "3 times a day", "every 0.333", True), ("often", "every other week", "every 14", True),
    ("often", "2027-03-01", "once, look 2027-03-01", True), ("often", "5 February 2027", "once, look 2027-02-05", True), ("often", "February 5, 2027", "once, look 2027-02-05", True), ("often", "13.2.2027", "once, look 2027-02-13", True),
    ("often", "every week, look on 5 February 2027", "every 7, look 2027-02-05", True), ("often", "every week. Look again on 2027-02-05", "every 7, look 2027-02-05", True),
    ("often", "5.2.2027", "a day that is either 5 February or 2 May", False), ("often", "in two weeks", "one time, in fourteen days", False), ("often", "for two weeks every day", "every day, for fourteen days", False),
    ("often", "several times a week", "more than twice a week", False), ("often", "every day from 4 January 2027", "every day, beginning then", False), ("often", "when it rains", "when it rains", False),
    ("often", "once with each new company that joins from 11 January to 22 January 2027. Look again on 5 February 2027", "again and again", False), ("often", "not every day", "seldom", False),
    ("often", "once we have the papers", "one time or more, later", False), ("often", "every day except Sunday", "six days a week", False), ("often", "never", "not at all", False), ("often", "2026-02-31", "no such day", False),
    ("often", "one evening a week, when the children are away", "about weekly", False), ("often", "twice", "two times", False), ("often", "before 5 February 2027", "some day before", False), ("often", "until 5 February 2027", "again and again until then", False),
    ("often", "every day until 5 February 2027", "every 1, look 2027-02-05", True), ("often", "once or twice", "one or two times", False), ("often", "once every week or so", "about weekly", False), ("often", "every week, not on 5 February 2027", "every week but one", False),
    # whether both ways were tried under the same conditions
    ("alike", "yes", "yes", True), ("alike", "Yes.", "yes", True), ("alike", "the same", "yes", True), ("alike", "yes, no difference", "yes", True), ("alike", "no", "no", True), ("alike", "I don't know", "unknown", True), ("alike", "can’t say", "unknown", True),
    ("alike", "they were in two towns", "no", False), ("alike", "each week was different", "no", False), ("alike", "yes, except on Monday", "no", False), ("alike", "no difference at all", "yes", False), ("alike", "not the same people", "no", False),
    ("alike", "yes and no", "partly", False), ("alike", "the same people, another room", "partly", False), ("alike", "no idea", "unknown", True), ("alike", "dont know", "unknown", True), ("alike", "i dont know", "unknown", True), ("alike", "idk", "unknown", True), ("alike", "?", "unknown", True), ("alike", "dont knwo", "unknown", True), ("alike", "yess", "yes", True), ("alike", "yse", "yes", True),
    ("alike", "noo", "no", True), ("alike", "on", "nothing", False), ("alike", "know", "nothing", False), ("alike", "i know they were not", "no", False), ("alike", "yes, I think", "unknown", False),
    # whether notes that read the same were separate events
    ("separate", "yes", "yes", True), ("separate", "no", "no", True), ("separate", "yes, each was another person", "yes", False), ("separate", "the same event", "no", False), ("separate", "each one noted it, but it was one evening", "no", False), ("separate", "not all", "partly", False),
    # whether what must not happen did
    ("harm", "no", "no", True), ("harm", "No, nobody was hurt.", "no", True), ("harm", "yes", "yes", True), ("harm", "don't know", "unknown", True), ("harm", "No: one alto was laughed at", "yes", False), ("harm", "nobody, except my son", "yes", False),
    ("harm", "nothing I know of", "unknown", False), ("harm", "nobody asked them", "unknown", False), ("harm", "no more than usual", "yes", False), ("harm", "not badly", "yes", False), ("harm", "one child cried", "yes", False), ("harm", "no one", "no", False),
    # what must not happen
    ("never", "nothing", "none", True), ("never", "none", "none", True), ("never", "a month without pay", "named", True), ("never", "somebody gets hurt", "named", True), ("never", "nothing, really", "none", False),
    ("never", "no pay for a month", "named", False), ("never", "nobody may be left out", "named", False), ("never", "I don't know", "unknown", True), ("never", "dunno", "unknown", True), ("often", "dont know", "unknown", True), ("often", "3", "every 3 or 3 times", False), ("often", "yes but i cant ride when it snows", "often, not always", False), ("harm", "2", "nothing", False), ("harm", "yes but only sometimes", "yes", False), ("never", "I can't think of anything", "none", False), ("never", "there is nothing", "none", False), ("never", "the children don't eat", "named", False),
    # how it went
    ("went", "it worked", "pass", True), ("went", "It didn't work.", "fail", True), ("went", "it went well", "pass", True), ("went", "pass", "pass", True), ("went", "8/10", "8/10", True), ("went", "45", "45", True), ("went", "80%", "80%", True),
    ("went", "it worked badly, one cried", "in between", False), ("went", "yes and no", "in between", False), ("went", "it worked, 45 minutes", "45", False), ("went", "it worked, but two left", "in between", False), ("went", "no problem, it went well", "pass", False),
    ("went", "nobody came", "fail", False), ("went", "it worked for the others", "fail", False), ("went", "not bad", "pass", False),
    # which direction of a metric is better, in its own words
    ("better", "Minutes until they sleep, fewer is better", "lower", True), ("better", "Minutes lost (lower is better)", "lower", True), ("better", "Points; more is better", "higher", True),
    ("better", "Orders lost each week", "lower", False), ("better", "Hours of sleep, more is better, but only up to nine", "in between", False), ("better", "Weight, where less is not better", "higher", False), ("better", "Costs we recovered", "higher", False),
]


def test_the_table_is_large_enough():
    assert len(TABLE) >= 60 and len({(key, said) for key, said, _, _ in TABLE}) == len(TABLE)


@pytest.mark.parametrize("key, said, meant, plain", TABLE, ids=[f"{key}: {said}" for key, said, _, _ in TABLE])
def test_an_answer_is_read_rightly_or_asked_about(key, said, meant, plain):
    read = closed_answers.read(key, said).meaning
    assert read in (ASKED, meant) and (read == meant or not plain), (read, meant)


def test_every_answer_that_is_asked_about_has_choices_that_are_read_as_they_say():
    for key, said, _, _ in TABLE:
        if closed_answers.read(key, said).meaning == ASKED and key != "better":
            offered = closed_answers.choices(key, said)
            assert len(offered) >= 2, (key, said)
            for one in offered:
                assert key == "went" or closed_answers.read(key, closed_answers.with_meaning(one.meaning, said)).words == said and closed_answers.read(key, closed_answers.with_meaning(one.meaning, said)).meaning, (key, said, one)


def test_how_many_are_asked():
    asked = sum(closed_answers.read(key, said).meaning == ASKED for key, said, _, _ in TABLE)
    plain = sum(p for *_, p in TABLE)
    assert asked == len(TABLE) - plain, f"{len(TABLE) - asked} read, {asked} asked"
