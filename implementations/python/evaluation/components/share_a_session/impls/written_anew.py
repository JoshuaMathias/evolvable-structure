"""The simplest rule: both pages are written whole each time, from the specifications and the record alone."""
from esoi.ui.share_a_session import session_page
from share_a_session.look import look


def build(meter):
    def pages(kind, args):
        page = ""
        for _ in range(args.get("times", 1)):
            page = session_page.status_page(args["facts"], "") if kind == "status" else session_page.answers_page("", args["entries"])
        return look(page, args["find"])
    return pages
