# agent/optimizer.py

from pulp import *


class BudgetOptimizer:

    def optimise(
        self,
        campaigns,
        total_budget
    ):

        model = LpProblem(
            "BudgetAllocation",
            LpMaximize
        )

        alloc = {}

        for c in campaigns:

            alloc[c["campaign"]] = LpVariable(
                c["campaign"],
                lowBound=0
            )

        model += lpSum(
            alloc[c["campaign"]] *
            (1 / max(c["cpa"], 0.01))
            for c in campaigns
        )

        model += lpSum(
            alloc.values()
        ) <= total_budget

        model.solve()

        return {
            k: v.varValue
            for k, v in alloc.items()
        }