from utils.parser import Segment

def priority_np(processes):
    time = 0
    completed = 0
    segments = []
    ctx = 0
    log = []

    while completed < len(processes):
        ready = [p for p in processes if p.arrival <= time and p.remaining > 0]
        if not ready:
            time += 1
            continue
        p = min(ready, key=lambda x: (x.priority, x.arrival, x.pid))
        p.start_time = time
        start = time
        time += p.remaining
        p.remaining = 0
        p.completion_time = time
        segments.append(Segment(p.pid, start, time))
        completed += 1
        ctx += 1
    return segments, processes, ctx, log