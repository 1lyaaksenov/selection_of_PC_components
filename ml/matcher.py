def best_match(name, table):
    """
    fuzzy-like matching без sklearn
    """

    name = name.lower()
    best = None

    for k, v in table.items():
        if k in name:
            if best is None or len(k) > len(best[0]):
                best = (k, v)

    return best[1] if best else None