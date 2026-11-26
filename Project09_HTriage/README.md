# Hospital Triage System - Project 09

A heap-backed queue that decides the patient order with a priority system.
A higher severity (1-5) is seen first.
Patients with equal severity are treated in the order in which they arrive (FIFO).

The ordering works by having each heap entry as a tuple `(-severity, arrival_order, name)`:
- `heapq` is a min-heap so severity is negated, a value of `5` is seen as `-5` and `4` as a `-4` (sorted by most urgent), so the bigger number sorts ahead of the smaller number, prioritizing the severity
- the arrival counter`s job is to break ties so patients with equal severity come in the order they arrived
- the name does not affect ordering, it is just data that is stored

## Files
- `triage_system.py` - includes the `TriageSystem` class that is built on a private list kept with `heapq` as a min-heap 
- `main.py` - driver that adds eight patients, peeks at queue, peeks at the queue in priority order, and shows the empty queue and invalid input handling
- `test_triage_system.py` - unittest suite (includes 7 tests)
## Running
    python main.py
    python -m unittest test_triage_system -v

Expected treatment order:
Sofia, Alice, Charlie, Tom, Rachel, Diana, Bob, Eli
