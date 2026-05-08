# Import random module
# This module is used to generate random request IDs
import random


# Create a list of servers
# These servers will handle client requests
servers = ["Server-1", "Server-2", "Server-3"]


# Create empty list to store client requests
requests = []


# Generate 10 random client requests
for i in range(10):

    # Generate random number between 1000 and 9999
    request_id = random.randint(1000, 9999)

    # Create request name and store in list
    requests.append(f"Request-{request_id}")


# Display all generated requests
print("CLIENT REQUESTS\n")

for request in requests:
    print(request)


# Display heading for load balancing
print("\nLOAD BALANCING USING ROUND ROBIN\n")


# Variable used to track current server index
# Initially first server index is 0
server_index = 0


# Traverse all client requests one by one
for request in requests:

    # Select server using current index
    selected_server = servers[server_index]

    # Display which request is assigned to which server
    print(f"{request} assigned to {selected_server}")

    # Move to next server
    server_index += 1

    # If index becomes equal to total servers
    # restart again from first server
    if server_index >= len(servers):
        server_index = 0


# Display summary information
print("\nSUMMARY")

# Display total number of requests
print(f"Total Requests = {len(requests)}")

# Display total number of servers
print(f"Total Servers = {len(servers)}")




# Explanation:

# This program simulates load balancing in distributed systems.

# Load balancing means distributing client requests among multiple servers so that no single server gets overloaded.

# The program uses the Round Robin load balancing algorithm.

# In Round Robin:

# Requests are distributed one by one to each server.
# After the last server, assignment starts again from the first server.

# Example:

# Request-1 -> Server-1
# Request-2 -> Server-2
# Request-3 -> Server-3
# Request-4 -> Server-1

# Program working:

# Three servers are created.
# Ten random client requests are generated.
# Each request is assigned to a server.
# Server assignment happens in circular order.
# Finally summary is displayed.

# Advantages of Round Robin:

# Simple to implement
# Equal distribution of requests
# Prevents server overload
# Improves performance

# Applications:

# Cloud computing
# Web servers
# Distributed systems
# Traffic management
# Microservices