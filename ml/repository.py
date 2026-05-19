from db import SessionLocal
from models import MLBuild, MLComponent


# =====================
# BUILD
# =====================

def save_ml_build(data: dict):
    session = SessionLocal()

    try:
        obj = MLBuild(
            price=data["price"],
            cpu_score=data["cpu_score"],
            gpu_score=data["gpu_score"],
            total_score=data["total_score"],
            raw_json=data["raw"]
        )

        session.add(obj)
        session.commit()

    except Exception as e:
        session.rollback()
        print("ML_BUILD ERROR:", e)

    finally:
        session.close()


# =====================
# COMPONENT
# =====================

def save_ml_component(type_, name, score, raw=None):
    session = SessionLocal()

    try:
        obj = MLComponent(
            type=type_,
            name=name,
            score=score,
            raw_json=raw
        )

        session.add(obj)
        session.commit()

    except Exception as e:
        session.rollback()
        print("ML_COMPONENT ERROR:", e)

    finally:
        session.close()