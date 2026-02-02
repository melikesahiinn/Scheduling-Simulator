class Process:
    def __init__(self, pid, arrival, burst, priority):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        self.remaining = burst
        self.start_time = None
        self.completion_time = None

class Segment:
    def __init__(self, pid, start, end):
        self.pid = pid
        self.start = start
        self.end = end

def parse_processes(filename):
    processes = []
    with open(filename) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            pid, a, b, p = line.split()
            processes.append(Process(pid, int(a), int(b), int(p)))
    return processes