def compute_build_score(cpu, gpu, ram, ssd):
    return (
        cpu * 0.5 +
        gpu * 0.4 +
        ram * 10 +
        ssd * 0.1
    )


def price_performance(score, price):
    if price == 0:
        return 0
    return score / price