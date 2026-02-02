import argparse
from utils.parser import parse_processes
from utils.gantt import print_gantt
from utils.statistics import compute_statistics

from algorithms.fcfs import fcfs
from algorithms.sjf import sjf
from algorithms.srtf import srtf
from algorithms.rr import rr
from algorithms.priority_np import priority_np
from algorithms.priority_p import priority_p

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--algo', required=True)
    parser.add_argument('--quantum', type=int)
    args = parser.parse_args()

    processes = parse_processes(args.input)

    if args.algo == "FCFS":
        result = fcfs(processes)
    elif args.algo == "SJF":
        result = sjf(processes)
    elif args.algo == "SRTF":
        result = srtf(processes)
    elif args.algo == "RR":
        result = rr(processes, args.quantum)
    elif args.algo == "PRIO_NP":
        result = priority_np(processes)
    elif args.algo == "PRIO_P":
        result = priority_p(processes)
    else:
        raise ValueError("Unknown algorithm")

    segments, processes, ctx, log = result
    print_gantt(segments)

    stats = compute_statistics(processes)
    for r in stats:
        print(r)

    print("Context switches:", ctx)

if __name__ == "__main__":
    main()