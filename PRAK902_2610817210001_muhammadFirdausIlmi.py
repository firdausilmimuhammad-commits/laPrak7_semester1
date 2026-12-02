scores = list(map(int, input().split()))

scores.sort()
highest = max(scores)
lowest = min(scores)
average = sum(scores) / len(scores)

print(f"Nilai urut : {scores}")
print(f"Tertinggi : {highest}")
print(f"Terendah : {lowest}")
print(f"Rata-rata : {average:.2f}")