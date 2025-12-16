from reader import read_custom
import csv

data = read_custom("data.col")

with open("output.csv", "w", newline="") as f:
    writer = csv.writer(f)
    headers = data.keys()
    writer.writerow(headers)

    for i in range(len(next(iter(data.values())))):
        writer.writerow([data[h][i] for h in headers])

print("Custom → CSV completed")
