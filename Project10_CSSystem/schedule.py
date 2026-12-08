import csv
from schedule_item import ScheduleItem

class Schedule:
    Columns = [
        "Catalog",
        "Component",
        "Instructor",
        "Section",
        "Session",
        "Subject",
        "CapEnrl",
        "TotEnrl",
        "Units"
    ]

    def __init__(self):
        self._sections = {}
        self.warnings = []

    def add_entry(self, item):
        key = item.get_key()
        if key in self._sections:
            self.warnings.append(f"Duplicate key {key}: skipped record, kept existing")
            return False
        self._sections[key] = item
        return True

    def load_csv(self, path):
        with open(path, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            missing = [column for column in self.Columns if column not in reader.fieldnames]
            if missing:
                raise ValueError(f"Missing required columns: {missing}")
            for row in reader:
                try:
                    item = ScheduleItem(
                        Catalog=row["Catalog"],
                        Component=row["Component"],
                        Instructor=row["Instructor"],
                        Section=row["Section"],
                        Session=row["Session"],
                        Subject=row["Subject"],
                        CapacityEnroll=int(row["CapEnrl"]),
                        TotalEnroll=int(row["TotEnrl"]),
                        Units=int(row["Units"])
                    )
                except (TypeError, ValueError) as error:
                    self.warnings.append(
                        f"Malformed row skip ({row.get('Subject')}) "
                        f"{row.get('Catalog')} {row.get('Section')}: {error}"
                    )
                    continue
                self.add_entry(item)

    def get_section(self, subject, catalog, section):
        key = (
            subject.strip().upper(),
            catalog.strip(),
            section.strip().upper()
        )
        return self._sections.get(key)

    def search(self, subject=None, catalog=None, section=None, instructor=None):
        results = []
        for item in self._sections.values():
            if subject and item.Subject.strip().upper() != subject.strip().upper():
                continue
            if catalog and item.Catalog.strip() != catalog.strip():
                continue
            if section and item.Section.strip().upper() != section.strip().upper():
                continue
            if instructor and item.instructor_name() != instructor.strip().casefold():
                continue
            results.append(item)
        results.sort(key=lambda item: (item.Subject, item.Catalog, item.Section, item.Instructor))
        return results

    def entries(self):
        return sorted(
            self._sections.values(),
            key=lambda item: (item.Subject, item.Catalog, item.Section, item.Instructor)
        )

    def __len__(self):
        return len(self._sections)

