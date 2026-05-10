<<<<<<< HEAD
#PROBLEM STATEMENT: Design a distributed application using MapReduce under Hadoop for: a) Character counting in a given text file. b) Counting no. of occurrences of every word in a given text file.

from functools import reduce
from collections import defaultdict

# Sentence
text = "hello world hello python world hello"

# Character Count
print("Total Characters =", len(text))

# Split words
words = text.lower().split()

# MAP phase
mapped = list(map(lambda word: (word, 1), words))

# SHUFFLE phase
shuffled = defaultdict(list)

for word, count in mapped:
    shuffled[word].append(count)

# REDUCE phase
reduced = {
    word: reduce(lambda a, b: a + b, counts)
    for word, counts in shuffled.items()
}

# Word Count Result
print("\nWord Occurrences:\n")

for word, count in reduced.items():
=======
#PROBLEM STATEMENT: Design a distributed application using MapReduce under Hadoop for: a) Character counting in a given text file. b) Counting no. of occurrences of every word in a given text file.

from functools import reduce
from collections import defaultdict

# Sentence
text = "hello world hello python world hello"

# Character Count
print("Total Characters =", len(text))

# Split words
words = text.lower().split()

# MAP phase
mapped = list(map(lambda word: (word, 1), words))

# SHUFFLE phase
shuffled = defaultdict(list)

for word, count in mapped:
    shuffled[word].append(count)

# REDUCE phase
reduced = {
    word: reduce(lambda a, b: a + b, counts)
    for word, counts in shuffled.items()
}

# Word Count Result
print("\nWord Occurrences:\n")

for word, count in reduced.items():
>>>>>>> 4cd7c3d45be4e06fc49bf5535d8bd68090c95003
    print(word, "=", count)