# CPU Scheduling Simulator
**Student Name:** Melike ŞAHİN
**Student ID:** 220204010
**Section:** 2

This project is a CPU Process Scheduling Simulator implemented in Python 3.
The simulator models how an operating system schedules processes using different classical scheduling algorithms. It produces detailed execution logs, ASCII Gantt charts, and performance comparison graphs using Matplotlib.
The main objective of this project is to analyze the trade-offs between scheduling algorithms in terms of waiting time, turnaround time, response time, and context switching behavior.

## Implemented Algorithms

1.  **FCFS (First-Come First-Served)**
A non-preemptive scheduling algorithm.
Processes are executed strictly in the order they arrive.
Simple to implement but suffers from the convoy effect.
2.  **SJF (Shortest Job First – Non-preemptive)**
Selects the process with the shortest burst time among the arrived processes.
Reduces average waiting time compared to FCFS.
May cause starvation for long processes.
3.   **SRTF (Shortest Remaining Time First – Preemptive)**
Preemptive version of SJF.
The running process can be interrupted if a newly arrived process has a shorter remaining time.
Produces very low average waiting and turnaround times, but increases context switches.
4.  **Round Robin (RR)**
Preemptive algorithm with a fixed time quantum.
Ensures fairness by giving each process CPU time in cyclic order.
Provides good response time, especially for interactive systems.
Small quantum values increase context switching overhead.
5.   **Priority Scheduling**
Each process is assigned a priority value (lower value means higher priority).
Non-preemptive: The highest priority process runs until completion.
Preemptive: The CPU switches immediately if a higher priority process arrives.
Can cause starvation without priority aging.

## Execution Logs
For each algorithm, the simulator generates a detailed event-based execution log, including:
Process arrivals
Process start and preemption events
Process completions
Context switches
These logs are useful for validating the correctness of preemptive scheduling behavior.

## Discussion of Results
Performance Overview
Based on the simulation results:
**SRTF** achieves the lowest average waiting time and turnaround time, since it always prioritizes the process closest to completion.
**FCFS** performs the worst when long processes arrive before short ones, clearly demonstrating the convoy effect.
**Round Robin** provides the best response time, making it suitable for time-sharing systems, but suffers from increased turnaround time due to frequent context switches.
**Priority Preemptive** improves response time for high-priority processes at the cost of additional context switches.
## Key Observations
Preemptive algorithms generally outperform non-preemptive ones in terms of response time.
Context switch count increases significantly in SRTF and RR.
Choosing a very small quantum in RR negatively impacts overall performance.

scheduler/
│
├── scheduler.py          
├── processes.txt         
│
├── algorithms/
│   ├── fcfs.py
│   ├── sjf.py
│   ├── srtf.py
│   ├── rr.py
│   ├── priority_np.py
│   └── priority_p.py
│
├── utils/
│   ├── parser.py         
│   ├── process.py        
│   ├── statistics.py    
│   ├── gantt.py          
│   ├── logger.py         
│   └── plotter.py        
│
└── graphs/
    ├── waiting.png
    └── turnaround.png

    ## Usage

**Prerequisites:**
- Python 3.7+
- `matplotlib` library:
  ```bash
  python -m pip install matplotlib
  ```

**Running the Simulator:**

1.  **Comparison Mode (All Algorithms):**
    - If quantum is provided, runs all including RR.
    - If quantum is missing, runs all non-RR algorithms.
    ```bash
    python scheduler.py --input processes.txt --algo ALL --quantum 2
    ```

2.  **Single Algorithm (e.g., Priority Non-Preemptive):**
    ```bash
    python scheduler.py --input processes.txt --algo "PRIO NP"
    ```

3.  **SRTF (Shortest Remaining Time First):**
    ```bash
    python scheduler.py --input processes.txt --algo SRTF
    ```

4.  **Round Robin with Custom Quantum:**
    ```bash
    python scheduler.py --input processes.txt --algo RR --quantum 4
    ```

## Input Format
The input file (`processes.txt`) should follow this format:
```
# pid arrival_time burst_time priority
P1 0 8 2
P2 1 4 1
P3 2 9 3
```

**Rules:**
- Lines starting with `#` are comments and are ignored.
- Fields are separated by whitespace (space or tab).
- `pid` is a string without spaces (e.g., P1, P2).
- `arrival_time`, `burst_time`, and `priority` are integers.
- Burst time must be positive.


## Discussion of Results
Which Algorithm Performed Best?
In the performed simulations, SRTF (Shortest Remaining Time First) produced the best overall performance in terms of:
Lowest average waiting time
Lowest average turnaround time
This is expected because SRTF always selects the process closest to completion, minimizing the time other processes spend waiting in the ready queue.
Surprising or Interesting Observations
Although Round Robin provides good response time, its average turnaround time was higher than expected due to frequent context switches.
FCFS performed significantly worse when a long process arrived early, clearly demonstrating the convoy effect.
Preemptive algorithms (SRTF and Priority Preemptive) improved response time but increased the number of context switches.
Priority-based scheduling showed potential starvation issues for low-priority processes.

### Performance Graphs
- `graphs/waiting_time.png`: Bar chart comparing average waiting times
- `graphs/turnaround_time.png`: Bar chart comparing average turnaround times

## Implementation Details

### Tie-Breaking Rules
When multiple processes have the same primary selection criterion:
1. **FCFS/SJF/SRTF:** Arrival Time (earlier arrivals first)
2. **All algorithms:** Process ID (alphabetically, e.g., P1 before P2)

### Context Switch Counting
A context switch occurs when the CPU switches from one process to another. The initial start is **not** counted as a switch.

### Preemption Logic
- **SRTF:** Checks for shorter remaining processes at each arrival event
- **Priority P:** Immediately switches if a higher priority process (lower number) arrives

### Gantt Chart Consolidation
Sequential blocks of the same process are consolidated into a single entry for readability (used in SRTF and Priority P).

## Testing & Validation

### Test Dataset
The provided `processes.txt` contains 12 processes with:
- Varied arrival times (0 to 22)
- Diverse burst times (2 to 18)
- Different priority levels (1 to 5)

This comprehensive dataset exercises all algorithm behaviors including:
- Idle CPU periods
- Preemption scenarios
- Priority-based decisions
- Long vs. short process interactions

### Verification
All metrics are verified by:
1. Comparing Gantt chart execution order with expected algorithm logic
2. Manual calculation of sample metrics (e.g., P1 turnaround time)
3. Cross-checking totals and averages
4. Validating context switch counts

## Performance Insights

### SRTF Optimality
SRTF achieves optimal average waiting time by always executing the process closest to completion. This minimizes the number of other waiting processes.

### Round Robin Fairness
RR ensures every process gets a chance to execute regularly, making response times predictable and fair. However, small quantum values increase overhead.

### Priority Scheduling Trade-offs
- Non-preemptive: Simple, low overhead
- Preemptive: Better response for high-priority jobs, higher complexity

## Future Enhancements
- [ ] Support for process priority aging to prevent starvation
- [ ] Multiple CPU cores simulation
- [ ] Real-time process constraints
- [ ] Load balancing between processors
- [ ] Interactive GUI for visualization
- [ ] Performance profiling and optimization
s
**Conclusion**
This project demonstrates the trade-offs between different CPU scheduling algorithms.
No single algorithm is optimal for all scenarios; the choice depends on system goals such as fairness, responsiveness, or throughput.

**Last Updated:** December 26, 2025  
**Python Version:** 3.7+  
**Status:** Complete (ready for submission)
