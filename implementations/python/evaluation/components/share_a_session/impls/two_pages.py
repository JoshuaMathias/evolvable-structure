"""CURRENT: only what the specifications hold is renewed; the rest of a page stays. Zero model calls."""
from esoi.ui.share_a_session import owner_page, session_page
from share_a_session.look import changed, held, look, needs_shown, typed


def build(meter):
    def pages(kind, args):
        if kind == "typed":
            return typed(args["page"], args["entries"])
        if kind == "changed":
            return changed(args["old"], args["page"], args["find"])
        if kind == "held":
            return held(args["page"])
        if kind == "needs":
            return needs_shown(args["page"], args["today"], args.get("before"))
        page = args.get("page", "")
        for _ in range(args.get("times", 1)):
            page = session_page.status_page(args["facts"], page) if kind == "status" else owner_page.answers_page(page, args["entries"])
        return look(page, args["find"])
    return pages
