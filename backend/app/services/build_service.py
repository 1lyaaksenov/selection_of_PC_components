from app.models.product import Product


def get_specs(product):
    return {s.key: s.value for s in product.specs}


def check_compatibility(build):
    """
    build = {
        "cpu_id": 1,
        "motherboard_id": 2,
        "ram_id": 3
    }
    """

    cpu = Product.query.get(build.get("cpu_id"))
    motherboard = Product.query.get(build.get("motherboard_id"))

    if not cpu or not motherboard:
        return False

    cpu_specs = get_specs(cpu)
    mb_specs = get_specs(motherboard)

    # Пример: socket
    if cpu_specs.get("socket") != mb_specs.get("socket"):
        return False

    return True


def generate_build(data):
    """
    data = {budget: 1000}
    """

    budget = data.get("budget", 1000)

    # очень простая логика
    cpu = Product.query.filter_by(category_id=1).first()
    gpu = Product.query.filter_by(category_id=2).first()

    return {
        "cpu": cpu.id if cpu else None,
        "gpu": gpu.id if gpu else None
    }