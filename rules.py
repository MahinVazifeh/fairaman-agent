from datetime import datetime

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

# Field path: (Python date format, format shown to the LLM)
DATE_RULES = {
    "SAMPLE.SAMPLE_INFO.sample_creation_date": ("%Y-%m-%d", "YYYY-MM-DD"),
    "SAMPLE.SAMPLE_EVENT.event_date": ("%Y-%m-%d", "YYYY-MM-DD"),
    "ENTRY.start_time": ("%Y-%m-%dT%H:%M:%S", "YYYY-MM-DDTHH:MM:SS"),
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

    for path, allowed in ALLOWED_VALUES.items():
        value = fields.get(path, "")
        if value == "":
            continue

        if value not in allowed:
            errors.append(f"{path}: '{value}' is not allowed. Use one of: {', '.join(allowed)}.")
    
    for path, (date_format, shown_format) in DATE_RULES.items():
        value = fields.get(path, "")
        if value == "":
            continue

        try:
            datetime.strptime(value, date_format)
        except ValueError:
            errors.append(f"{path}: '{value}' is not a valid date. Use the format {shown_format}.")
    
    return errors


if __name__ == "__main__":
    example = {
        "ENTRY.instrument.laser.wavelength": "banana",
        "ENTRY.measurement.exposure_time": "-5",
        "ENTRY.measurement.accumulation_count": "3",
        "SAMPLE.SAMPLE_DONOR.donor_sex": "blue",
        "SAMPLE.SAMPLE_EVENT.event_date": "32/13/2024",
    }
    for error in check_values(example):
        print(error)