# Import SimpleXMLRPCServer class
# This class helps us create an RPC server
from xmlrpc.server import SimpleXMLRPCServer


# Function to calculate factorial
# This function will be called remotely by the client
def factorial(n):

    # Check if number is negative
    # Factorial of negative numbers does not exist
    if n < 0:
        return "Invalid input"

    # Initialize result variable with 1
    # Because factorial multiplication starts from 1
    result = 1

    # Loop from 1 to n
    # Example: if n = 5
    # Loop will run: 1,2,3,4,5
    for i in range(1, n + 1):

        # Multiply current value with result
        # result = result * i
        result *= i

    # Return final factorial value
    return result


# Create RPC server object
# "localhost" means server runs on same computer
# 8000 is port number used for communication
server = SimpleXMLRPCServer(("localhost", 8000))


# Register factorial function to server
# Now client can call this function remotely
server.register_function(factorial, "factorial")


# Display message when server starts
print("Server running on port 8000...")


# Start server continuously
# Server waits for client requests forever
server.serve_forever()