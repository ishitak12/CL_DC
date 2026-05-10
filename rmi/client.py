import xmlrpc.client

s = xmlrpc.client.ServerProxy("http://localhost:8000/")

a = input("Enter first string: ")
b = input("Enter second string: ")

print("Concatenated String =", s.concat(a, b))