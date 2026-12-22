"""PAID ALTERNATIVE: the same brief with one open question and no defined levels, which is what a hurried reviewer asks."""
import json

from shared_fixtures import model_arms

ALTERNATIVE = True
PAID = True
QUESTION = "Is this change good structure that will enable progress over time? Answer with JSON only: {\"reason\": \"one sentence\", \"good\": true or false}"


def build(meter):
    chosen = model_arms.provider(meter)

    def judge(kind, args):
        brief = "\n\n".join(f"{name.replace('_', ' ').upper()}\n{text}" for name, text in args.items())
        reply = chosen.answer([{"role": "user", "content": f"{brief}\n\n{QUESTION}"}], model=model_arms.model())
        return {"passes": bool(json.loads(reply[reply.find("{"):reply.rfind("}") + 1])["good"]), "Belongs": None, "Builds": None}
    return judge
