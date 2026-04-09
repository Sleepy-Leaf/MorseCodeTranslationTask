import socket

serverIP = input("Enter the server IP: ")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((serverIP, 8080))

response = s.recv(1024).decode()
print(response)

s.close()
