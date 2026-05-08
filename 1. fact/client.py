# Import xmlrpc client library
# Used to connect client with RPC server
import xmlrpc.client


# Create connection with server
# Server is running on localhost and port 8000
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")


# Take integer input from user
n = int(input("Enter a number: "))


# Call remote factorial function on server
# Number is sent to server
# Server calculates factorial
# Result is returned to client
result = proxy.factorial(n)


# Display received result
print("Factorial =", result)


# Remote Procedure Call (RPC) is a communication technology that is used by one program to make a 
# request to another program for utilizing its service on a network without even knowing the network’s 
# details. A function call or a subroutine call are other terms for a procedure call. 
# It is based on the client-server concept. The client is the program that makes the request, and 
# the server is the program that gives the service. 