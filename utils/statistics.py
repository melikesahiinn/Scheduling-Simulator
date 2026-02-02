def compute_statistics(processes):
    rows = []
    for p in processes:
        turnaround = p.completion_time - p.arrival
        waiting = turnaround - p.burst
        response = p.start_time - p.arrival
        rows.append({
            "pid": p.pid,
            "arrival": p.arrival,
            "burst": p.burst,
            "completion": p.completion_time,
            "turnaround": turnaround,
            "waiting": waiting,
            "response": response
        })
    return rows