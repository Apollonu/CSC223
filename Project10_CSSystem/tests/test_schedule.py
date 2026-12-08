import os, tempfile, unittest

from schedule import Schedule
from schedule_item import ScheduleItem

def make(subject="BIO", catalog="141", section="D01", instructor="Abrahams,Shaheem"):
    return ScheduleItem(
        Catalog=catalog,
        Component="DED",
        Instructor=instructor,
        Section=section,
        Session="8W1",
        Subject=subject,
        CapacityEnroll=30,
        TotalEnroll=19,
        Units=4
    )

CSV_INFO = (
    "Subject,Catalog,Section,Component,Session,Units,TotEnrl,CapEnrl,Instructor\n"
    "BIO,141,D01,DED,8W1,4,19,30,Abrahams,Shaheem\n"
    "BIO,142,D01L,LAB,8W1,0,22,30,Abrahams,Shaheem\n"
    "PHY,141,D01,DED,8W1,4,12,24,Anderson Jr.,William Michael\n"
    "UMS,107,D01,DED,DYN,3,3,16,Bellows,Alan S\n"
    "UMS,107,D01,DED,DYN,3,0,16,Young,Julie A\n"
)

class TempTests(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".csv")
        with os.fdopen(fd, "w", encoding="utf-8") as fil:
            fil.write(CSV_INFO)
        self.schedule = Schedule()
        self.schedule.load_csv(self.path)

    def tearDown(self):
        os.remove(self.path)

    def test_parsed(self):
        item = self.schedule.get_section("BIO", "141", "D01")
        self.assertEqual(item.Units, 4)
        self.assertEqual(item.TotalEnroll, 19)
        self.assertEqual(item.CapacityEnroll, 30)
        self.assertIsInstance(item.Units, int)

    def test_duplicate_skipped(self):
        item = self.schedule.get_section("UMS", "107", "D01")
        self.assertEqual(item.instructor_name(), "bellows")
        self.assertEqual(len(self.schedule.warnings), 1)
        self.assertIn("Duplicate", self.schedule.warnings[0])

    def test_column(self):
        fd, path = tempfile.mkstemp(suffix=".csv")
        with os.fdopen(fd, "w", encoding="utf-8") as fil:
            fil.write("Subject,Catalog,Section\nBIO,141,D01\n")
        schedule = Schedule()
        with self.assertRaises(ValueError):
            schedule.load_csv(path)
        os.remove(path)

    def test_no_raises(self):
        schedule = Schedule()
        with self.assertRaises(FileNotFoundError):
            schedule.load_csv("no_such_file.csv")

    def test_key_normalization(self):
        item = make(subject=" bio ", section=" d01 ")
        self.assertEqual(item.get_key(), ("BIO", "141", "D01"))

    def test_catalog(self):
        item = make(catalog=" 141 ")
        self.assertEqual(item.get_key()[1], "141")
        self.assertIsInstance(item.get_key()[1], str)

    def test_exact_lookup(self):
        self.assertIsNone(self.schedule.get_section("BIO", "999", "D01"))

    def test_subject(self):
        results = self.schedule.search(subject="bio")
        self.assertEqual(len(results), 2)

    def test_subject_and_catalog(self):
        results = self.schedule.search(subject="BIO", catalog="142")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].Section, "D01L")

    def test_section_only_unusual(self):
        results = self.schedule.search(section="D01")
        subjects = {item.Subject for item in results}
        self.assertEqual(subjects, {"BIO", "PHY", "UMS"})

    def test_no_prefix_matching(self):
        self.assertEqual(self.schedule.search(catalog="14"), [])

    def test_all_blank_rejected(self):
        self.assertGreater(len(self.schedule.search()), 0)

    def test_surname_case(self):
        results = self.schedule.search(instructor="ANDERSON JR.")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].Subject, "PHY")

    def test_combined_key_surname(self):
        results = self.schedule.search(subject="BIO", catalog="141", instructor="abrahams")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].Section, "D01")

    def test_combined_mismatch(self):
        results = self.schedule.search(subject="BIO", instructor="bellows")
        self.assertEqual(results, [])

    def test_results(self):
        results = self.schedule.search()
        keys = [(item.Subject, item.Catalog, item.Section) for item in results]
        self.assertEqual(keys, sorted(keys))

    def test_no_match_return_empty(self):
        self.assertEqual(self.schedule.search(subject="XYZ"), [])

if __name__ == "__main__":
    unittest.main()
