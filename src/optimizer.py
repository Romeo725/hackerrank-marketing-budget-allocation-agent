# Constraint checking
# Ad scoring
# Budget allocation
def allocate_budget(df, total_budget):
    """
    Simple MVP budget allocation
    """

    df = df.copy()

    # Score based on ROAS and Conversion Rate
    df["score"] = (df["roas"] * 0.7) + (df["cvr"] * 0.3)

    total_score = df["score"].sum()

    if total_score == 0:
        df["recommended_budget"] = 0
        return df

    df["recommended_budget"] = (
        df["score"] / total_score
    ) * total_budget

    return df
