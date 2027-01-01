"""The simplest rule: both pages are written whole each time, from the specifications and the record alone."""
from esoi.ui.share_a_session import owner_page, session_page
from share_a_session.look import changed, held, look, needs_shown, typed


def build(meter):
    def pages(kind, args):
        if kind == "typed":
            return typed("", args["entries"])
        if kind == "changed":
            return changed("", args["page"], args["find"])
        if kind == "held":
            return held(args["page"])
        if kind == "needs":
            return needs_shown(args["page"], args["today"], args.get("before"))
        page = ""
        for _ in range(args.get("times", 1)):
            page = session_page.status_page(args["facts"], "") if kind == "status" else owner_page.answers_page("", args["entries"])
        return look(page, args["find"])
    return pages
