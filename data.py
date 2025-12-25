n = int(input())

with open("data.txt", "r") as file:
    lines = file.readlines()

if n <= 0 or n > len(lines):
    print("روز وارده معتبر نیست")
else:
    pull_ups = lines[n - 1].strip()
    print(f"Day {n}, {pull_ups} pull ups")
