import heapq

class TriageSyystem:
    '''
        Heap-backed priority queue
        Order goes from high severity -> low severity
        An entry is (-severity, arrival_order, name)
    '''
    def __init__(self):
        self._heap = []
        self._next_arrival = 0

    def add_patient(self, name, severity):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name cannot be an empty string")
        if not isinstance(severity, int) or isinstance(severity, bool)
            or severity < 1 or severity > 5:
                raise ValueError("severity must be an integer between 1-5")
        heapq.heappush(self._heap, (-severity, self._next_arrival, name))
        self._next_arrival += 1

    def process_next(self):
        if not self._heap:
            return None
        return heapq.heappop(self._heap)

    def peek_next(self):
        if not self._heap:
            return None
        return self._heap[0]

    def is_empty(self):
        return len(self._heap) == 0

    def size(self):
        return len(self._heap)

    def clear(self):
        self._heap = []
