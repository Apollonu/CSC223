from schedule import Schedule

def prompt(message):
    return input(message).strip()

def header():
    print(
        f"{'Subject':<8} {'Catalog':<8} {'Section':<7} "
        f"{'Component':<5} {'Session':<5} {'Units':>3} "
        f"{'Enrolled':>7} {'Instructor'}"
    )
    print("-" * 70)

def results(items):
    if not items:
        print("No matching courses found.")
        return
    header()
    for item in items:
        print(item.format())
    print(f"\n{len(items)} results.")

def get_key():
    subject = prompt("Subject: ")
    catalog = prompt("Catalog: ")
    section = prompt("Section: ")
    if not (subject and catalog and section):
        print("Three parts of the key are required")
        return None
    return subject, catalog, section

def get_criteria(access):
    fields = {
        "subject": prompt("Subject (skip if blank): "),
        "catalog": prompt("Catalog (skip if blank): "),
        "section": prompt("Section (skip if blank): ")
    }
    if access:
        fields["instructor"] = prompt("Instructor surname (skip if blank): ")
    if not any(fields.values()):
        print("Enter at least one field")
        return None
    return fields

def main():
    csv_path = "courses.csv"
    schedule = Schedule()
    try:
        schedule.load_csv(csv_path)
    except FileNotFoundError:
        print(f"Could not find {csv_path}. Put the file in the appropriate directory")
        return
    print(f"Loaded {len(schedule)} sections")
    for warning in schedule.warnings:
        print(warning)

    while True:
        print(
            "-------- Course Schedule System --------",
            "\n 1. Display entire schedule",
            "\n 2. Find course by full key",
            "\n 3. Search for any combination of key fields",
            "\n 4. Search by instructor surname",
            "\n 5. Search by key fields AND instructor surname",
            "\n 0. Exit"
        )

        choice = prompt("Choose an option: ")
        match choice:
            case "0":
                print("Closing Program")
                return
            case "1":
                results(schedule.entries())
            case "2":
                key = get_key()
                if key:
                    result = schedule.get_section(*key)
                    results([] if result is None else [result])
            case "3":
                criteria = get_criteria(access=False)
                if criteria:
                    results(schedule.search(**criteria))
            case "4":
                instructor = prompt("Instructor surname: ")
                if instructor:
                    results(schedule.search(instructor=instructor))
                else:
                    print("Enter a surname to search")
            case "5":
                criteria = get_criteria(access=True)
                if criteria:
                    results(schedule.search(**criteria))
            case _:
                print(f"'{choice}' is not a valid option. (0-5)")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nClosing Program")
