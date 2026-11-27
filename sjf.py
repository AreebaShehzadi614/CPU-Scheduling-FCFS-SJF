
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
