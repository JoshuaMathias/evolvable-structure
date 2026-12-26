"""The simplest rule: both pages are written whole each time, from the specifications and the record alone."""
from esoi.ui.share_a_session import owner_page, session_page
from share_a_session.look import look, typed


def build(meter):
    def pages(kind, args):
        if kind == "typed":
            return typed("", args["entries"])
        page = ""
        for _ in range(args.get("times", 1)):
            page = session_page.status_page(args["facts"], "") if kind == "status" else owner_page.answers_page("", args["entries"])
        return look(page, args["find"])
    return pages
