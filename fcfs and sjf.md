# CPU Scheduling Algorithms: FCFS and SJF

Python implementation of two non-preemptive CPU scheduling algorithms, **First Come First Serve (FCFS)** and **Shortest Job First (SJF)**, made for the Operating System Lab.

| | |
|---|---|
| **Student** | Areeba Shehzadi |
| **Class** | BSCS – 5A |
| **Course Code** | 242201007 |
| **Course** | Operating System – Lab |
| **Institute** | Institute of Space Technology, KICSIT, Kahuta Campus |

---

## Features

- Takes the number of processes and the burst time of each process as input
- Calculates **Waiting Time (WT)** and **Turnaround Time (TAT)** for every process
- Shows **Average Waiting Time** and **Average Turnaround Time**
- Prints a text-based **Gantt Chart**

> **Assumption:** all processes arrive at time 0. FCFS follows the input order, while SJF sorts the processes by burst time.

## Formulas

- `WT = Completion time of previous process − Arrival time` (arrival time = 0)
- `TAT = WT + BT`
- `Average WT = Sum of all WT / Number of processes`
- `Average TAT = Sum of all TAT / Number of processes`

## Project Structure

```
.
├── fcfs.py
├── sjf.py
├── README.md
└── screenshots/
    ├── fcfs-code-1.png
    ├── fcfs-code-2.png
    ├── fcfs-input.png
    ├── fcfs-output.png
    ├── sjf-code-1.png
    ├── sjf-code-2.png
    ├── sjf-input.png
    └── sjf-output.png
```

## How to Run

```bash
python fcfs.py
python sjf.py
```

Requires Python 3.x.

---

## 1. FCFS: First Come First Serve

Processes are executed in the order they arrive (FIFO).

### Code

![FCFS Code Part 1](screenshots/fcfs-code-1.png)
![FCFS Code Part 2](screenshots/fcfs-code-2.png)

```python
n = int(input("Enter number of processes: "))

bt = []

for i in range(n):
    b = int(input(f"Enter Burst Time for P{i+1}: "))
    bt.append(b)

processes = list(range(1, n+1))

wt = [0] * n
tat = [0] * n

# Calculate Waiting Time
for i in range(1, n):
    wt[i] = wt[i-1] + bt[i-1]

# Calculate Turnaround Time
for i in range(n):
    tat[i] = wt[i] + bt[i]

# Display Process Table
print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")

for i in range(n):
    print(f"P{processes[i]}\t{bt[i]}\t\t{wt[i]}\t\t{tat[i]}")

# Calculate Averages
print("\nAverage Waiting Time:", sum(wt)/n)
print("Average Turnaround Time:", sum(tat)/n)

# Display Gantt Chart
print("\nGantt Chart:")

print("|", end=" ")
for i in range(n):
    print(f"P{processes[i]}", end=" | ")

print("\n0", end="")

time = 0
for i in range(n):
    time += bt[i]
    print(f"{time:>5}", end="")

print()
```

### Sample Input

![FCFS Input](screenshots/fcfs-input.png)

```
Enter number of processes: 4
Enter Burst Time for P1: 5
Enter Burst Time for P2: 3
Enter Burst Time for P3: 8
Enter Burst Time for P4: 6
```

### Output

![FCFS Output](screenshots/fcfs-output.png)

```
Process Burst Time      Waiting Time    Turnaround Time
P1      5               0               5
P2      3               5               8
P3      8               8               16
P4      6               16              22

Average Waiting Time: 7.25
Average Turnaround Time: 12.75

Gantt Chart:
| P1 | P2 | P3 | P4 |
0    5    8   16   22
```

### Gantt Chart

| P1 | P2 | P3 | P4 |
|:--:|:--:|:--:|:--:|
| 0 – 5 | 5 – 8 | 8 – 16 | 16 – 22 |

### Key Points

- **Type:** Non-preemptive
- **Rule:** Processes execute in input/arrival order
- **Advantage:** Simple and easy to implement
- **Disadvantage:** A short process may wait behind a long one (convoy effect)

---

## 2. SJF: Shortest Job First

The process with the smallest burst time is executed first. The program sorts the processes in ascending order of burst time before calculating waiting and turnaround times.

### Code

![SJF Code Part 1](screenshots/sjf-code-1.png)
![SJF Code Part 2](screenshots/sjf-code-2.png)

```python
n = int(input("Enter number of processes: "))

bt = []

for i in range(n):
    b = int(input(f"Enter Burst Time for P{i+1}: "))
    bt.append(b)

processes = list(range(1, n+1))

# Sort according to Burst Time
for i in range(n):
    for j in range(i+1, n):
        if bt[i] > bt[j]:
            bt[i], bt[j] = bt[j], bt[i]
            processes[i], processes[j] = processes[j], processes[i]

wt = [0] * n
tat = [0] * n

# Calculate Waiting Time
for i in range(1, n):
    wt[i] = wt[i-1] + bt[i-1]

# Calculate Turnaround Time
for i in range(n):
    tat[i] = wt[i] + bt[i]

# Display Process Table
print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")

for i in range(n):
    print(f"P{processes[i]}\t{bt[i]}\t\t{wt[i]}\t\t{tat[i]}")

# Calculate Averages
print("\nAverage Waiting Time:", sum(wt)/n)
print("Average Turnaround Time:", sum(tat)/n)

# Display Gantt Chart
print("\nGantt Chart:")

print("|", end=" ")
for i in range(n):
    print(f"P{processes[i]}", end=" | ")

print("\n0", end="")

time = 0
for i in range(n):
    time += bt[i]
    print(f"{time:>5}", end="")

print()
```

### Sample Input

![SJF Input](screenshots/sjf-input.png)

```
Enter number of processes: 4
Enter Burst Time for P1: 5
Enter Burst Time for P2: 3
Enter Burst Time for P3: 8
Enter Burst Time for P4: 6
```

### Output

![SJF Output](screenshots/sjf-output.png)

```
Process Burst Time      Waiting Time    Turnaround Time
P2      3               0               3
P1      5               3               8
P4      6               8               14
P3      8               14              22

Average Waiting Time: 6.25
Average Turnaround Time: 11.75

Gantt Chart:
| P2 | P1 | P4 | P3 |
0    3    8   14   22
```

### Gantt Chart

| P2 | P1 | P4 | P3 |
|:--:|:--:|:--:|:--:|
| 0 – 3 | 3 – 8 | 8 – 14 | 14 – 22 |

### Key Points

- **Type:** Non-preemptive in this implementation
- **Rule:** The process with the shortest burst time executes first
- **Advantage:** Often gives a lower average waiting time
- **Disadvantage:** Longer processes may wait a long time (starvation)

---

## 3. Comparison

| Feature | FCFS | SJF |
|---|---|---|
| Full form | First Come First Serve | Shortest Job First |
| Selection rule | Input/arrival order | Smallest burst time first |
| Preemption | Non-preemptive | Non-preemptive in this program |
| Average waiting time | May be higher | Often lower |
| Main disadvantage | Convoy effect | Starvation of long jobs |

| Metric (same input) | FCFS | SJF |
|---|---|---|
| Average Waiting Time | 7.25 | 6.25 |
| Average Turnaround Time | 12.75 | 11.75 |

## Conclusion

FCFS executes processes in their given order, whereas SJF selects the process with the shortest burst time. For the same burst times, SJF produces a lower average waiting time than FCFS. Both programs assume that all processes arrive at time 0.
