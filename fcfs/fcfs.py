def main():
    n = int(input("Enter total number of processes (maximum 20): "))
    if n <= 0 or n > 20:
        print("Invalid number of processes.")
        return

    bt = []
    print("\nEnter Process Burst Time:")
    for i in range(n):
        burst = int(input(f"P[{i + 1}]: "))
        bt.append(burst)

    wt = [0] * n
    tat = [0] * n

    for i in range(1, n):
        wt[i] = sum(bt[:i])

    print("\nProcess\t\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        tat[i] = bt[i] + wt[i]
        print(f"P[{i + 1}]\t\t{bt[i]}\t\t{wt[i]}\t\t{tat[i]}")

    avwt = sum(wt) / n
    avtat = sum(tat) / n

    print(f"\nAverage Waiting Time: {avwt:.2f}")
    print(f"Average Turnaround Time: {avtat:.2f}")


if __name__ == "__main__":
    main()