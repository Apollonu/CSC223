import heapq

class TriageSyystem:
    def __init__(self):
        self._heap = []
        self._next_arrival = 0

    def add_patient(self, name, severity):
        heapq.heappush(self._heap, (severity, self._next_arrival, name))
        self._next_arrival = 0

    def process_next(self):
        if not self._heap
            return None
        return heapq.heapop(self._heap)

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
