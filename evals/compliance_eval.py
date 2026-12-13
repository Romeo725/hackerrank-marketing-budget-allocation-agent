from utils.metrics import return_rate


def check_return_rate(returns, orders, threshold):
    if orders <= 0:
        raise ValueError("Cannot verify return-rate compliance without orders")

    actual_rate = return_rate(returns, orders)
    assert actual_rate <= threshold, (
        f"Return rate {actual_rate:.2%} exceeds limit {threshold:.2%}"
    )
    return actual_rate