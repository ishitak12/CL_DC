import random

servers = ["Server1", "Server2", "Server3"]

# Round Robin
print("Round Robin")

for i in range(6):
    print("Request", i + 1, "->", servers[i % 3])


# Least Connections
print("\nLeast Connections")

connections = [0, 0, 0]

for i in range(6):

    least = connections.index(min(connections))

    print("Request", i + 1, "->", servers[least])

    connections[least] += 1


# Least Response Time
print("\nLeast Response Time")

response = [0.5, 0.2, 0.8]

for i in range(6):

    fastest = response.index(min(response))

    print("Request", i + 1, "->", servers[fastest])

    response[fastest] = random.uniform(0.1, 1.0)