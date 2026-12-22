"""PAID: the live measure: both questions of the structure-fit scale in one call, a refusal read a second time. The model is the one the environment names (shared_fixtures.model_arms)."""
from esoi.optimization.provide_measuring_solutions.measuring.structure_fit.interface import BELONGS, BUILDS, Brief, rate
from shared_fixtures import model_arms

PAID = True


def build(meter):
    chosen = model_arms.provider(meter)

    def ask(prompt):
        return chosen.answer([{"role": "user", "content": prompt}], model=model_arms.model())

    def judge(kind, args):
        found = rate(Brief(**args), ask)
        return {"passes": found.passed, BELONGS: found.level(BELONGS), BUILDS: found.level(BUILDS)}
    return judge
