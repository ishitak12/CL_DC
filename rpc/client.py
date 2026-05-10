import xmlrpc.client

# Connect to server
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

# Take input from user
num = int(input("Enter a number: "))

# Call remote factorial function
result = proxy.factorial(num)

# Display result
print("Factorial is:", result)