from collections import deque
from utils.parser import Segment

def rr(processes, quantum):
    time = 0
    q = deque()
    segments = []
    ctx = 0
    log = []
    processes = sorted(processes, key=lambda x: (x.arrival, x.pid))
    i = 0

    while q or i < len(processes):
        while i < len(processes) and processes[i].arrival <= time:
            q.append(processes[i])
            i += 1
        if not q:
            time += 1
            continue
        p = q.popleft()
        if p.start_time is None:
            p.start_time = time
        run = min(quantum, p.remaining)
        start = time
        time += run
        p.remaining -= run
        segments.append(Segment(p.pid, start, time))
        ctx += 1
        while i < len(processes) and processes[i].arrival <= time:
            q.append(processes[i])
            i += 1
        if p.remaining > 0:
            q.append(p)
        else:
            p.completion_time = time
    return segments, processes, ctx, log