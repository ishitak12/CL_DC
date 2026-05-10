from xmlrpc.server import SimpleXMLRPCServer

server = SimpleXMLRPCServer(("localhost", 8000))

def concat(a, b):
    return a + b

server.register_function(concat, "concat")

print("Server running...")

server.serve_forever()