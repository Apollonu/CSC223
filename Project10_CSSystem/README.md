# Course Schedule System - Project 10

A console based menu app that loads a course schedule CSV file and stores each section in a dictionary keyed with a normalized tuple. Partial key and instructor name searches filter across all of the stored records.

Section and Subject matching is not case sensitive, Catalog will match text with equality only. The instructor surname is before the first comma. Multiple fields can be supplied with AND.

## Files
    - `schedule_item.py` - includes the `ScheduleItem` class that holds 9 fields
    - `schedule.py` - includes the `Schedule` class which is built off a dictionary keyed by a tuple, loads `courses.csv` and full key lookups are included
    - `main.py` - driver that loads the csv, prints a menu with 5 choices, checks for valid entries and displays a sorted result board
    - `courses.csv` - read only source data
    - `tests/test_schedule.py` - unittest suite (includes 17 tests)

## Running
    1. Put `courses.csv` in the project directory
    2. python main.py
    3. Choose 0-5 from the menu, with 0 exiting the program
    4. For unittest suite run python -m unittest discover -s tests -v

