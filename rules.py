# Field path: (smallest value, largest value, unit)
NUMBER_RULES = {
    "ENTRY.instrument.laser.wavelength": (200, 1100, "nm"),
    "ENTRY.measurement.exposure_time": (0.001, 3600, "s"),
    "ENTRY.measurement.accumulation_count": (1, 10000, "scans"),
}

# Field path: words that are allowed
ALLOWED_VALUES = {
    "SAMPLE.SAMPLE_DONOR.donor_sex": ["Female", "Male", "Unknown", "Undifferentiated", "Not applicable"],
    "SAMPLE.SAMPLE_INFO.sample_source": ["Human", "Animal", "Environment", "Cell culture", "Synthetic"],
}

def clean_values(fields):
    """Return a copy of fields with capital letters and extra spaces fixed."""
    cleaned = fields.copy()

    for path, allowed in ALLOWED_VALUES.items():
        value = fields.get(path, "").strip()
        for word in allowed:
            if value.lower() == word.lower():
                cleaned[path] = word

    return cleaned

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

    for path, allowed in ALLOWED_VALUES.items():
        value = fields.get(path, "")
        if value == "":
            continue

        if value not in allowed:
            errors.append(f"{path}: '{value}' is not allowed. Use one of: {', '.join(allowed)}.")
    
    return errors


if __name__ == "__main__":
    example = {
        "ENTRY.instrument.laser.wavelength": "banana",
        "ENTRY.measurement.exposure_time": "-5",
        "ENTRY.measurement.accumulation_count": "3",
        "SAMPLE.SAMPLE_DONOR.donor_sex": "female",
    }
    cleaned = clean_values(example)
    print("Sex after cleaning:", cleaned["SAMPLE.SAMPLE_DONOR.donor_sex"])

    for error in check_values(cleaned):
        print(error)