# Import SimpleXMLRPCServer class
# This class is used to create an RPC server
from xmlrpc.server import SimpleXMLRPCServer


# Define remote function
# This function will be called remotely by client
def concatenate_strings(str1, str2):

    # Concatenate two strings
    # Example:
    # str1 = "Hello"
    # str2 = "World"
    # Result = "HelloWorld"
    result = str1 + str2

    # Return concatenated result
    return result


# Create RPC server object
# localhost -> server runs on same computer
# 8000 -> port number for communication
server = SimpleXMLRPCServer(("localhost", 8000))


# Register function with server
# Client will call function using name "concatenate"
server.register_function(concatenate_strings, "concatenate")


# Display server startup message
print("RMI-style RPC Server Running on Port 8000...")


# Keep server running continuously
# Server waits for client requests forever
server.serve_forever()