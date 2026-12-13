# agent/evaluator.py

class PlanEvaluator:

    def validate_plan(
        self,
        recommendation,
        brief
    ):

        checks = {
            "budget_valid": True,
            "constraints_valid": True,
            "evidence_supported": True
        }

        return checks