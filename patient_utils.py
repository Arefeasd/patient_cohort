def get_patients_with_death_date(patient):
    patients = (
    patient.select(
            [
                "patient_id",
                "gender",
                "birth_date",
                "internal_death_date",
                "external_death_date",
            ]
        )
        .collect()
    )
    # consolidate death_age
    patients = patients.with_columns(
        pl.coalesce(["external_death_date", "internal_death_date"]).alias("death_date")
    ).select(["patient_id", "gender", "birth_date", "death_date"])
    return patients