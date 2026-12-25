"""CURRENT: only what the specifications hold is renewed; the rest of a page stays. Zero model calls."""
from esoi.ui.share_a_session import session_page
from share_a_session.look import look


def build(meter):
    def pages(kind, args):
        page = args.get("page", "")
        for _ in range(args.get("times", 1)):
            page = session_page.status_page(args["facts"], page) if kind == "status" else session_page.answers_page(page, args["entries"])
        return look(page, args["find"])
    return pages
