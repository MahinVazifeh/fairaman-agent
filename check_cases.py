import json
from pathlib import Path

from fairaman.metadata_management import check_core_fields
from rules import check_values

for answer_file in sorted(Path("data").glob("*/*.json")):
    answer = json.loads(answer_file.read_text(encoding="utf-8"))
    report = check_core_fields({answer_file.stem: answer})

    print(answer_file.stem)
    print("  missing core fields:", report.missing.get(answer_file.stem, []))
    print("  value errors:", check_values(answer))