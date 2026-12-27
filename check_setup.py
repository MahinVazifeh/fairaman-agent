from fairaman.metadata_management import check_core_fields

# Metadata for one file: {"file name": {"field path": "value"}}
metadata = {
    "test_file": {
        "SAMPLE.SAMPLE_DONOR.donor_id": "D001",
        "ENTRY.instrument.laser.wavelength": "banana",
        "PROJECT.project_id": "P01"
    }
}

# Ask FAIRaman which core fields are empty
report = check_core_fields(metadata)

# Show the missing fields for each file
for file_name, missing_fields in report.missing.items():
    print(f"{file_name}: {len(missing_fields)} missing fields")
    for field in missing_fields:
        print("  -", field)