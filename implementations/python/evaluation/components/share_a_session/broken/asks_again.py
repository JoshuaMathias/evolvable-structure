"""Broken on purpose: a question already on the page is asked again."""
from esoi.ui.share_a_session import owner_page, session_page
from share_a_session.look import look, typed


def build(meter):
    def pages(kind, args):
        if kind == "typed":
            return typed(args["page"], args["entries"])
        page = args.get("page", "")
        for _ in range(args.get("times", 1)):
            page = session_page.status_page(args["facts"], page.replace("<!-- esoi", "<!-- was")) if kind == "status" else owner_page.answers_page(page.replace("<!-- esoi", "<!-- was"), args["entries"])
        return look(page, args["find"])
    return pages
