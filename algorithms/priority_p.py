from utils.parser import Segment

def priority_p(processes):
    time = 0
    completed = 0
    segments = []
    ctx = 0
    current = None
    start_time = 0
    log = []

    while completed < len(processes):
        ready = [p for p in processes if p.arrival <= time and p.remaining > 0]
        if not ready:
            time += 1
            continue
        p = min(ready, key=lambda x: (x.priority, x.arrival, x.pid))

        if current != p:
            if current:
                segments.append(Segment(current.pid, start_time, time))
                ctx += 1
            current = p
            if p.start_time is None:
                p.start_time = time
            start_time = time

        p.remaining -= 1
        time += 1

        if p.remaining == 0:
            p.completion_time = time
            segments.append(Segment(p.pid, start_time, time))
            completed += 1
            current = None
            ctx += 1
    return segments, processes, ctx, log