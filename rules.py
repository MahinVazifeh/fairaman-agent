# Field path: (smallest value, largest value, unit)
NUMBER_RULES = {
    "ENTRY.instrument.laser.wavelength": (200, 1100, "nm"),
    "ENTRY.measurement.exposure_time": (0.001, 3600, "s"),
    "ENTRY.measurement.accumulation_count": (1, 10000, "scans"),
}


def check_values(fields):
    """Return a list of error messages. An empty list means no errors."""
    errors = []

    for path, (smallest, largest, unit) in NUMBER_RULES.items():
        value = fields.get(path, "")
        if value == "":
            continue  # empty fields are FAIRaman's job

        try:
            number = float(value)
        except ValueError:
            errors.append(f"{path}: '{value}' is not a number. Write only the number, in {unit}.")
            continue

        if not smallest <= number <= largest:
            errors.append(f"{path}: {value} is outside the range {smallest} to {largest} {unit}.")

    return errors


if __name__ == "__main__":
    example = {
        "ENTRY.instrument.laser.wavelength": "banana",
        "ENTRY.measurement.exposure_time": "-5",
        "ENTRY.measurement.accumulation_count": "3",
    }
    for error in check_values(example):
        print(error)