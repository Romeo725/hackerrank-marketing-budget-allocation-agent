import json


class DecisionEngine:

    def process_case(
        self,
        case,
        scopes,
        deliveries,
        outcomes,
        secondary
    ):

        case_id = case["case_id"]

        budget = case["budget_usd"]

        limit = case["secondary_limit_pct"]

        eligible_scopes = scopes[
            (scopes["case_id"] == case_id)
            &
            (scopes["eligible"] == 1)
        ]

        candidates = []

        for _, scope in eligible_scopes.iterrows():

            scope_id = scope["scope_id"]

            scope_deliveries = deliveries[
                deliveries["scope_id"]
                == scope_id
            ]

            for _, delivery in scope_deliveries.iterrows():

                delivery_id = delivery["delivery_id"]

                outcome_rows = outcomes[
                    outcomes["delivery_id"]
                    == delivery_id
                ]

                outcome_count = (
                    outcome_rows["count"].sum()
                )

                if outcome_count == 0:
                    continue

                spend = delivery["spend_usd"]

                cost = spend / outcome_count

                secondary_rows = secondary[
                    secondary["delivery_id"]
                    == delivery_id
                ]

                metric_value = None

                if len(secondary_rows):

                    row = secondary_rows.iloc[0]

                    if row["denominator"] > 0:

                        metric_value = (
                            row["numerator"]
                            /
                            row["denominator"]
                        ) * 100

                candidates.append(
                    {
                        "ad_id":
                        delivery["ad_id"],

                        "scope_id":
                        scope_id,

                        "delivery_id":
                        delivery_id,

                        "cost":
                        cost,

                        "secondary":
                        metric_value
                    }
                )

        valid_candidates = []

        for item in candidates:

            if (
                item["secondary"] is not None
                and
                item["secondary"] <= limit
            ):
                valid_candidates.append(item)

        valid_candidates.sort(
            key=lambda x: x["cost"]
        )

        allocations = []

        remaining = budget

        for item in valid_candidates:

            if remaining <= 0:
                break

            allocation = min(
                remaining,
                50
            )

            allocations.append(
                {
                    "ad_variant_id":
                    item["ad_id"],

                    "scope":
                    {
                        "scope_id":
                        item["scope_id"]
                    },

                    "allocation_usd":
                    allocation
                }
            )

            remaining -= allocation

        return {
            "case_id":
                case_id,

            "allocations_json":
                json.dumps(allocations),

            "unallocated_budget_usd":
                float(remaining),

            "decision_metrics_json":
                "[]",

            "creative_recommendations_json":
                "[]",

            "comparisons_json":
                "[]",

            "evidence_refs_json":
                "[]",

            "rationale":
                f"Allocated budget to lowest-cost ads meeting the {case['secondary_metric']} limit."
        }
