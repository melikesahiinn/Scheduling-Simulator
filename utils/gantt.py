def print_gantt(segments):
    print("\nGantt Chart:")
    for s in segments:
        print(f"| {s.pid} ({s.start}-{s.end}) ", end="")
    print("|")