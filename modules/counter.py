# src/counter.py
from collections import deque

class OccupancyCounter:
    def __init__(self, window_size=10):
        self.window_size = window_size
        self.counts = deque(maxlen=window_size)

    def update(self, current_count):
        self.counts.append(current_count)

    def get_average(self):
        return sum(self.counts) / len(self.counts) if self.counts else 0

    def get_max(self):
        return max(self.counts) if self.counts else 0
