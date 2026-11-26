from triage_system import TriageSystem
def main():
    queue = TriageSystem()

    patients = [
        ("Sofia", 5),
        ("Bob", 2),
        ("Charlie", 4),
        ("Diana", 3),
        ("Eli", 1),
        ("Tom", 4),
        ("Alice", 5),
        ("Rachel", 4)
    ]

    print("---- adding patients from queue ----")
    for name, severity, in patients:
        queue.add_patient(name, severity)
        print(f"waiting: {queue.size()}, next: {queue.peek_next()}")

    print("---- peek testing ----")
    before = queue.size()
    print(
        f"peek_next() -> {queue.peek_next()}",
        f"\nsize before: {before}, size after: {queue.size()}",
        "\n---- treatment order ----"
    )
    while not queue.is_empty():
        name, severity = queue.process_next()
        print(f"treating {name} (severity {severity})")

    print(
        "---- empty queue ----",
        f"\nprocess_next() on empty -> {queue.process_next()}",
        f"\npeek_next() on empty -> {queue.peek_next()}",
        "\n---- invalid input ----"
    )
    try:
        queue.add_patient("Nobody", 9)
    except ValueError as error:
        print(f"rejected: {error}")
    try:
        queue.add_patient("", 3)
    except ValueError as error:
        print(f"rejected: {error}")

if __name__ == "__main__":
    main()
