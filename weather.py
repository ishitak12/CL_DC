from collections import defaultdict

# Weather dataset
data = [
    ("2020", 35),
    ("2020", 40),
    ("2021", 30),
    ("2021", 32),
    ("2022", 45),
    ("2022", 43)
]

# MAP
mapped = defaultdict(list)

for year, temp in data:
    mapped[year].append(temp)

# REDUCE
reduced = {}

for year in mapped:
    reduced[year] = sum(mapped[year]) / len(mapped[year])

# Result
print("Hottest Year:", max(reduced, key=reduced.get))
print("Coolest Year:", min(reduced, key=reduced.get))