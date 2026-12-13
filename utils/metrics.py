# utils/metrics.py

def ctr(clicks, impressions):
    return clicks / impressions if impressions else 0


def cvr(conversions, clicks):
    return conversions / clicks if clicks else 0


def cpa(spend, orders):
    return spend / orders if orders else float("inf")


def return_rate(returns, orders):
    return returns / orders if orders else 0