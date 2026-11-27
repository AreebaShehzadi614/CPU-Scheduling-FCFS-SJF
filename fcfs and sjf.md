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



### Sample Input

![FCFS Input](screenshots/fcfs-input.png)



### Output

![FCFS Output](screenshots/fcfs-output.png)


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


### Sample Input

![SJF Input](screenshots/sjf-input.png)



### Output

![SJF Output](screenshots/sjf-output.png)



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
