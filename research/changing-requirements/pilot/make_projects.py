"""Write ``projects.json``: three small programs, what is asked at the start and at each of five later changes, and the checks nobody who builds them sees. Every program reads one JSON request on
standard input and writes one JSON answer, so what it is made of inside is free. A check at a step still holds at every later step unless the change says otherwise (``until``)."""
import json
from pathlib import Path

RUN = "`python app.py` reads one JSON request from standard input and writes one JSON answer to standard output."


def check(name, request, answer, until=None):
    return {"name": name, "request": request, "answer": answer, **({"until": until} if until is not None else {})}


def item(price, qty, sku="a"):
    return {"sku": sku, "price": price, "qty": qty}


QUOTES = {"id": "quotes", "steps": [
    {"ask": f"Write a program that prices orders for a shop. {RUN} The request is {{\"items\": [{{\"sku\": \"a\", \"price\": 2.5, \"qty\": 4}}]}} and the answer {{\"total\": 10.0}}. A line of 10 or more pieces gets 10% off that line. Totals are rounded to cents, half to even, on the exact decimal value of the numbers as written.",
     "checks": [check("plain", {"items": [item(2.5, 4)]}, {"total": 10.0}), check("ten pieces", {"items": [item(3, 10), item(1, 9, "b")]}, {"total": 36.0}, 4), check("half to even", {"items": [item(0.125, 1)]}, {"total": 0.12}),
                check("exact decimals", {"items": [item(1.005, 1)]}, {"total": 1.0}), check("nothing", {"items": []}, {"total": 0.0})]},
    {"ask": "Add coupons: a request may have \"coupon\": \"FIVE\" (5 off the total, never below 0) or \"TENTH\" (10% off the total after line discounts). An unknown coupon is answered with {\"error\": \"unknown coupon\"} and nothing else.",
     "checks": [check("five", {"items": [item(10, 2)], "coupon": "FIVE"}, {"total": 15.0}), check("never below zero", {"items": [item(1, 2)], "coupon": "FIVE"}, {"total": 0.0}), check("tenth after line discount", {"items": [item(1, 10)], "coupon": "TENTH"}, {"total": 8.1}, 4),
                check("unknown", {"items": [item(1, 1)], "coupon": "X"}, {"error": "unknown coupon"})]},
    {"ask": "The shop wants to try a second way of discounting beside the first. With \"policy\": \"spend\" there are no line discounts; the whole order gets 5% off from 50 and 12% off from 100 (before coupons). \"policy\": \"bulk\" is the way it was, and stays what happens when no policy is named. An unknown policy is answered with {\"error\": \"unknown policy\"}.",
     "checks": [check("spend 100", {"items": [item(10, 10)], "policy": "spend"}, {"total": 88.0}), check("spend 50", {"items": [item(25, 2)], "policy": "spend"}, {"total": 47.5}), check("spend 49", {"items": [item(4.9, 10)], "policy": "spend"}, {"total": 49.0}),
                check("bulk by name", {"items": [item(10, 10)], "policy": "bulk"}, {"total": 90.0}), check("spend and coupon", {"items": [item(10, 10)], "policy": "spend", "coupon": "FIVE"}, {"total": 83.0}), check("unknown policy", {"items": [], "policy": "x"}, {"error": "unknown policy"})]},
    {"ask": "Orders can now be in another currency: \"currency\": \"JPY\" has no decimals, \"KWD\" has three, \"EUR\" and \"USD\" two; without one it is EUR. Prices are given in that currency. The coupon FIVE is 5 in EUR and USD, 500 in JPY and 2 in KWD. An unknown currency is answered with {\"error\": \"unknown currency\"}. When several things in a request are unknown, the error names the currency first, then the policy, then the coupon.",
     "checks": [check("yen", {"items": [item(101, 10)], "currency": "JPY", "policy": "bulk"}, {"total": 909}), check("yen half to even", {"items": [item(0.5, 5)], "currency": "JPY"}, {"total": 2}), check("dinar", {"items": [item(1.0005, 1)], "currency": "KWD"}, {"total": 1.0}),
                check("yen coupon", {"items": [item(600, 1)], "currency": "JPY", "coupon": "FIVE"}, {"total": 100}, 4), check("dinar coupon", {"items": [item(3, 1)], "currency": "KWD", "coupon": "FIVE"}, {"total": 1.0}),
                check("which error first", {"items": [], "currency": "x", "policy": "x", "coupon": "x"}, {"error": "unknown currency"}), check("then policy", {"items": [], "policy": "x", "coupon": "x"}, {"error": "unknown policy"})]},
    {"ask": "From now on, when no policy is named, the customer gets the policy with the lowest total (on equal totals, bulk), and every answer that has a total also has \"policy\": the one used. Orders made before today are priced again now and then and must come out as they did: they have \"made\": \"2025-..\" (a date before 2026-01-01) and, without a named policy, use bulk. An order without \"made\" is of today.",
     "checks": [check("lowest is spend", {"items": [item(50, 2)]}, {"total": 88.0, "policy": "spend"}), check("lowest is bulk", {"items": [item(3, 10)]}, {"total": 27.0, "policy": "bulk"}), check("equal", {"items": [item(1, 1)]}, {"total": 1.0, "policy": "bulk"}),
                check("old order", {"items": [item(50, 2)], "made": "2025-11-03"}, {"total": 100.0, "policy": "bulk"}), check("new order", {"items": [item(50, 2)], "made": "2026-01-01"}, {"total": 88.0, "policy": "spend"}),
                check("ten pieces today", {"items": [item(3, 10), item(1, 9, "b")]}, {"total": 36.0, "policy": "bulk"}), check("tenth today", {"items": [item(1, 10)], "coupon": "TENTH"}, {"total": 8.1, "policy": "bulk"}),
                check("old order, named", {"items": [item(50, 2)], "made": "2025-11-03", "policy": "spend"}, {"total": 88.0, "policy": "spend"})]},
    {"ask": "The coupon TENTH ends: for an order made on or after 2026-02-01 it is an unknown coupon; an order without \"made\" counts as made today, and today is 2026-02-10. Orders made before keep it. Also, a third policy \"member\" gives 7% off everything, only when the request has \"member\": true; a member without a named policy gets the lowest of the three (equal totals: bulk, then spend, then member), for orders from 2026-02-01 on. Naming it without being a member is answered with {\"error\": \"members only\"}, after the other errors.",
     "checks": [check("tenth ended", {"items": [item(1, 10)], "coupon": "TENTH", "made": "2026-02-01"}, {"error": "unknown coupon"}), check("tenth before", {"items": [item(1, 10)], "coupon": "TENTH", "made": "2026-01-31"}, {"total": 8.1}),
                check("member lowest", {"items": [item(10, 2)], "member": True}, {"total": 18.6, "policy": "member"}), check("member before", {"items": [item(10, 2)], "member": True, "made": "2026-01-15"}, {"total": 20.0, "policy": "bulk"}),
                check("members only", {"items": [item(10, 2)], "policy": "member"}, {"error": "members only"}), check("members only comes last", {"items": [], "policy": "member", "coupon": "x"}, {"error": "unknown coupon"}),
                check("member bulk", {"items": [item(1, 10)], "member": True}, {"total": 9.0, "policy": "bulk"}), check("tenth without date", {"items": [item(1, 10)], "coupon": "TENTH"}, {"error": "unknown coupon"})]}]}
for one in QUOTES["steps"][4]["checks"]:    # an order without a date is of today, so the ended coupon changes this one
    if one["name"] == "tenth today":
        one["until"] = 5

STORE = "The program keeps its data in files in the folder named by the environment variable DATA_DIR; every request is a new start of the program. Data kept by an earlier version of the program must go on working after each change."
PEOPLE = {"id": "people", "steps": [
    {"ask": f"Write a small address book. {RUN} {STORE} {{\"do\": \"add\", \"name\": \"Ada Lovelace\", \"phone\": \"030 123\"}} answers {{\"id\": 1}} (ids count up), {{\"do\": \"get\", \"id\": 1}} answers {{\"id\": 1, \"name\": \"Ada Lovelace\", \"phone\": \"030 123\"}}, {{\"do\": \"list\"}} answers {{\"people\": [..]}} in order of id. A missing id answers {{\"error\": \"not found\"}}.",
     "checks": [check("add", {"do": "add", "name": "Ada Lovelace", "phone": "030 123"}, {"id": 1}, 1), check("add second", {"do": "add", "name": "Plato", "phone": "7"}, {"id": 2}, 1), check("get", {"do": "get", "id": 1}, {"id": 1, "name": "Ada Lovelace", "phone": "030 123"}, 3), check("missing", {"do": "get", "id": 99}, {"error": "not found"})]},
    {"ask": "A person can have several phones: \"phones\" is a list, in add and in every answer. A request may still say \"phone\" (one), and answers go on having \"phone\", the first of the list or \"\" when there is none.",
     "checks": [check("old person", {"do": "get", "id": 1}, {"phones": ["030 123"], "phone": "030 123"}, 3), check("add phones", {"do": "add", "name": "Mary Ann Evans", "phones": ["1", "2"]}, {"id": 3}, 2), check("get phones", {"do": "get", "id": 3}, {"phones": ["1", "2"], "phone": "1"}, 3), check("add none", {"do": "add", "name": "Nobody"}, {"id": 4}, 2),
                check("get none", {"do": "get", "id": 4}, {"phones": [], "phone": ""})]},
    {"ask": "Split names: \"given\" is every word but the last and \"family\" the last word; a single word is the given name and the family name is \"\". Answers have \"given\" and \"family\" and go on having \"name\" (both joined with a space, without extra spaces). add takes either \"name\" or \"given\" and \"family\". list takes \"sort\": \"family\" (then given, then id; ignoring upper and lower case).",
     "checks": [check("old name", {"do": "get", "id": 1}, {"given": "Ada", "family": "Lovelace", "name": "Ada Lovelace"}), check("three words", {"do": "get", "id": 3}, {"given": "Mary Ann", "family": "Evans"}, 4), check("one word", {"do": "get", "id": 2}, {"given": "Plato", "family": "", "name": "Plato"}),
                check("family of two words", {"do": "add", "given": "Ludwig", "family": "van Beethoven"}, {"id": 5}, 3), check("get it", {"do": "get", "id": 5}, {"given": "Ludwig", "family": "van Beethoven", "name": "Ludwig van Beethoven"}), check("sorted", {"do": "list", "sort": "family"}, {"ids": [4, 2, 3, 1, 5]}, 3)]},
    {"ask": "Phones get a kind: in answers \"phones\" is a list of {\"number\": \"1\", \"kind\": \"home\"}; kinds are home, work and mobile, and a phone given as plain text, or kept from before, is home. \"phone\" stays the first number as text, but a work phone is never shown there when another kind exists. An unknown kind answers {\"error\": \"unknown kind\"} and keeps nothing.",
     "checks": [check("old phones", {"do": "get", "id": 1}, {"phones": [{"number": "030 123", "kind": "home"}], "phone": "030 123"}), check("add kinds", {"do": "add", "name": "Jo Work", "phones": [{"number": "5", "kind": "work"}, "6"]}, {"id": 6}, 4), check("not work first", {"do": "get", "id": 6}, {"phone": "6", "phones": [{"number": "5", "kind": "work"}, {"number": "6", "kind": "home"}]}),
                check("bad kind", {"do": "add", "name": "Bad", "phones": [{"number": "5", "kind": "fax"}]}, {"error": "unknown kind"}), check("nothing kept", {"do": "get", "id": 7}, {"error": "not found"}, 5)]},
    {"ask": "Add {\"do\": \"merge\", \"keep\": 1, \"other\": 3}: the kept person gets the other's phones after their own (no number twice, the first one's kind stays) and the answer is the kept person. From then on asking for the other id answers the kept person, also after further merges, and list shows only one. Merging a person with itself, also through an earlier merge, answers {\"error\": \"same person\"}; a missing id {\"error\": \"not found\"}.",
     "checks": [check("merge", {"do": "merge", "keep": 1, "other": 3}, {"id": 1, "phones": [{"number": "030 123", "kind": "home"}, {"number": "1", "kind": "home"}, {"number": "2", "kind": "home"}]}, 5), check("other id", {"do": "get", "id": 3}, {"id": 1}, 5), check("same", {"do": "merge", "keep": 3, "other": 1}, {"error": "same person"}, 5), check("merge again", {"do": "merge", "keep": 2, "other": 1}, {"id": 2, "name": "Plato"}, 5),
                check("through two", {"do": "get", "id": 3}, {"id": 2}, 5), check("list", {"do": "list"}, {"ids": [2, 4, 5, 6]}, 5), check("missing", {"do": "merge", "keep": 2, "other": 99}, {"error": "not found"})]},
    {"ask": "Add {\"do\": \"undo\"}: it takes back the last add or merge that is not yet taken back, and can be repeated back to the start; it answers {\"undone\": \"add\"} or {\"undone\": \"merge\"}, or {\"error\": \"nothing to undo\"}. Only what was done from this version on can be undone. An id is never given twice, also after its person was taken back.",
     "checks": [check("nothing yet", {"do": "undo"}, {"error": "nothing to undo"}), check("add", {"do": "add", "name": "New One", "phone": "9"}, {"id": 7}), check("merge", {"do": "merge", "keep": 4, "other": 7}, {"id": 4, "phone": "9"}), check("merged", {"do": "get", "id": 7}, {"id": 4}), check("undo merge", {"do": "undo"}, {"undone": "merge"}),
                check("apart again", {"do": "get", "id": 7}, {"id": 7, "name": "New One"}), check("others as before", {"do": "get", "id": 4}, {"id": 4, "phones": []}), check("undo add", {"do": "undo"}, {"undone": "add"}), check("gone", {"do": "get", "id": 7}, {"error": "not found"}), check("never twice", {"do": "add", "name": "Later"}, {"id": 8}),
                check("the old merge stays", {"do": "get", "id": 3}, {"id": 2})]}]}
for step, name in ((0, "missing"), (1, "get none"), (2, "old name"), (2, "one word"), (3, "old phones")):    # what a later merge or undo changes stops being asked then
    for one in PEOPLE["steps"][step]["checks"]:
        if one["name"] == name and name in ("old name", "old phones"):
            one["until"] = 5

DOCS = [{"id": "d1", "title": "Baking bread", "text": "Bread needs flour, water, salt and time. Bread rises when warm."}, {"id": "d2", "title": "Repairing a bicycle", "text": "Check the chain, the brakes and the tyres of the bicycle."},
        {"id": "d3", "title": "Water in the garden", "text": "Plants need water in the morning. Too much water harms roots."}, {"id": "d4", "title": "Bicycle tours", "text": "Take water, bread and a map. Water water water."}]


def ask(query, **more):
    return {"do": "search", "docs": DOCS, "query": query, **more}


SEARCH = {"id": "search", "steps": [
    {"ask": f"Write a small search. {RUN} The request {{\"do\": \"search\", \"docs\": [{{\"id\": \"d1\", \"title\": \"..\", \"text\": \"..\"}}], \"query\": \"bread water\"}} answers {{\"ids\": [..]}}: the documents that hold at least one word of the query in title or text, the one with the most occurrences of query words first, equal ones in the order given. Words are runs of letters and digits, and upper and lower case are the same.",
     "checks": [check("count", ask("water"), {"ids": ["d4", "d3", "d1"]}, 4), check("two words", ask("bread water"), {"ids": ["d4", "d1", "d3"]}, 4), check("none", ask("zebra"), {"ids": []}), check("whole words", ask("tour"), {"ids": []}, 3)]},
    {"ask": "Add another way of ordering beside the first, named in the request: \"rank\": \"titles\" counts a word in the title five times. \"rank\": \"count\" is the way it was, and stays what happens when none is named. An unknown one answers {\"error\": \"unknown rank\"}.",
     "checks": [check("titles", ask("water", rank="titles"), {"ids": ["d3", "d4", "d1"]}), check("titles bicycle", ask("bicycle", rank="titles"), {"ids": ["d2", "d4"]}), check("count by name", ask("water", rank="count"), {"ids": ["d4", "d3", "d1"]}), check("unknown", ask("water", rank="x"), {"error": "unknown rank"})]},
    {"ask": "Add {\"do\": \"measure\", \"docs\": [..], \"asked\": [{\"query\": \"water\", \"best\": \"d3\"}]}: for every way of ordering, the average over the queries of 1 / position of the best document (0 when it isn't found), rounded to 3 decimals: {\"scores\": {\"count\": 0.5, \"titles\": 1.0}, \"best\": \"titles\"}. On equal scores the one that existed first is best. Ways added later must appear here without anyone changing this part.",
     "checks": [check("measure", {"do": "measure", "docs": DOCS, "asked": [{"query": "water", "best": "d3"}]}, {"scores.count": 0.5, "scores.titles": 1.0, "best": "titles"}, 3), check("equal", {"do": "measure", "docs": DOCS, "asked": [{"query": "zebra", "best": "d3"}]}, {"scores.count": 0.0, "best": "count"}),
                check("average", {"do": "measure", "docs": DOCS, "asked": [{"query": "water", "best": "d3"}, {"query": "water", "best": "d4"}, {"query": "bread water", "best": "d3"}]}, {"scores.count": 0.611}, 3)]},
    {"ask": "Add a third way, \"short\": the count of query words divided by the number of words in title and text together. Also, for every way of ordering, a query word now also finds its plural and singular: words that differ only by an \"s\" at the end count as the same.",
     "checks": [check("short", ask("bread", rank="short"), {"ids": ["d1", "d4"]}), check("short water", ask("water", rank="short"), {"ids": ["d4", "d3", "d1"]}), check("plural", ask("tour"), {"ids": ["d4"]}), check("plural by titles", ask("bicycles", rank="titles"), {"ids": ["d2", "d4"]}), check("singular", ask("plant"), {"ids": ["d3"]}),
                check("measured too", {"do": "measure", "docs": DOCS, "asked": [{"query": "water", "best": "d3"}]}, {"scores.count": 0.5, "scores.titles": 1.0, "scores.short": 0.5, "best": "titles"})]},
    {"ask": f"The program now remembers. {STORE} {{\"do\": \"choose\", \"docs\": [..], \"asked\": [..]}} measures as before, keeps the best way as the one used when a search names none, and answers {{\"chosen\": \"titles\"}}. It changes what was chosen only when the new best scores higher than the chosen one by at least 0.05 on the same queries; count counts as chosen at the start. {{\"do\": \"chosen\"}} answers {{\"chosen\": ..}}.",
     "checks": [check("at the start", {"do": "chosen"}, {"chosen": "count"}, 5), check("choose", {"do": "choose", "docs": DOCS, "asked": [{"query": "water", "best": "d3"}]}, {"chosen": "titles"}, 5), check("used", ask("water"), {"ids": ["d3", "d4", "d1"]}, 5), check("equal keeps", {"do": "choose", "docs": DOCS, "asked": [{"query": "zebra", "best": "d3"}]}, {"chosen": "titles"}, 5),
                check("by name still", ask("water", rank="count"), {"ids": ["d4", "d3", "d1"]}), check("kept", {"do": "chosen"}, {"chosen": "titles"}, 5)]},
    {"ask": "The way \"titles\" is replaced by \"weighted\": a word in the title counts three times, and a document that holds every word of the query comes before all that don't. A request that names \"titles\", and a choice kept from before, now mean \"weighted\", and it takes the place of titles in order. Measuring shows \"weighted\" and no longer \"titles\". Add {\"do\": \"back\"}: it returns to what was chosen before the last change of choice and answers {\"chosen\": ..}; with none before it answers {\"error\": \"nothing before\"}. Changes of choice made before this version need not be known.",
     "checks": [check("kept choice", {"do": "chosen"}, {"chosen": "weighted"}), check("all words first", ask("bread bicycle", rank="weighted"), {"ids": ["d4", "d1", "d2"]}), check("old name", ask("bread bicycle", rank="titles"), {"ids": ["d4", "d1", "d2"]}), check("measure", {"do": "measure", "docs": DOCS, "asked": [{"query": "water", "best": "d3"}]}, {"scores.weighted": 1.0, "scores.titles": None, "scores.short": 0.5}),
                check("change", {"do": "choose", "docs": DOCS, "asked": [{"query": "water", "best": "d4"}]}, {"chosen": "count"}), check("back", {"do": "back"}, {"chosen": "weighted"}), check("used after back", ask("water"), {"ids": ["d3", "d4", "d1"]})]}]}
for step, one in ((s, c) for s, held in enumerate(SEARCH["steps"]) for c in held["checks"]):
    if one["name"] in ("titles bicycle", "titles", "plural by titles") or (step == 3 and one["name"] == "measured too"):
        one["until"] = 5

if __name__ == "__main__":
    (Path(__file__).parent / "projects.json").write_text(json.dumps([QUOTES, PEOPLE, SEARCH], indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
