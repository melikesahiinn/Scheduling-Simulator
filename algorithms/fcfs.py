from utils.parser import Segment

def fcfs(processes):
    time = 0
    segments = []
    ctx = 0
    log = []

    for p in sorted(processes, key=lambda x: (x.arrival, x.pid)):
        if time < p.arrival:
            time = p.arrival
        p.start_time = time
        start = time
        time += p.burst
        p.completion_time = time
        segments.append(Segment(p.pid, start, time))
        ctx += 1
    return segments, processes, ctx, log