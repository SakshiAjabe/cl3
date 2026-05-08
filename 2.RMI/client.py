# Import xmlrpc client library
# Used to connect client with RPC server
import xmlrpc.client


# Create connection with server
# localhost -> same computer
# 8000 -> server port number
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")


# Take first string input from user
str1 = input("Enter first string: ")


# Take second string input from user
str2 = input("Enter second string: ")


# Call remote function on server
# Client sends strings to server
# Server concatenates strings remotely
# Result is returned back to client
result = proxy.concatenate(str1, str2)


# Display result
print("Concatenated String =", result)



# Server starts and waits for client requests.
# Client connects to server using XML-RPC.
# User enters two strings.
# Client sends both strings to server.
# Server concatenates strings using + operator.
# Server returns result to client.
# Client displays concatenated string.