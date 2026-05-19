def build_dataset(builds, enricher, db_session):

    results = []

    for b in builds:

        ml_row = convert_build(b, enricher)

        results.append(ml_row)

        db_session.execute(
            """
            INSERT INTO ml_builds
            (cpu_score, gpu_score, ram_gb, ssd_gb,
             psu_watt, price, total_score, price_performance, raw_json)
            VALUES
            (:cpu, :gpu, :ram, :ssd, :psu, :price, :score, :perf, :raw)
            """,
            {
                "cpu": ml_row["cpu_score"],
                "gpu": ml_row["gpu_score"],
                "ram": ml_row["ram_gb"],
                "ssd": ml_row["ssd_gb"],
                "psu": ml_row["psu_watt"],
                "price": ml_row["price"],
                "score": ml_row["total_score"],
                "perf": ml_row["price_perf"],
                "raw": str(ml_row["raw"])
            }
        )

    db_session.commit()

    return results