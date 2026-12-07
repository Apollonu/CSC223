from datacalsses import dataclass

@dataclass(frozen=True)
class ScheduleItem:
    Catalog: str
    Component: str
    Instructor: str
    Section: str
    Session: str
    Subject: str
    CapacityEnroll: int
    TotalEnroll: int
    Units: int

    def get_key(self):
        return (
            self.Subject.strip().upper(),
            self.Catalog.strip(),
            self.Section.strip().upper()
        )

    def instructor_name(self):
        return self.Instructor.split(",")[0].strip().casefold()

    def format(self):
        return (
            f"{self.Subject:<5} {self.Catalog:<6} {self.Section:<6} "
            f"{self.Component:<5} {self.Session:<4} {self.Units:>3} "
            f"{self.TotalEnroll:>4}/{self.CapacityEnroll:<4} {self.Instructor}"
        )
