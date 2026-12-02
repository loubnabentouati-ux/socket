import socket


ADDS=socket.gethostbyname(socket.gethostname())
PORT=12346

client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#CONNECT the socket to a server located at a given Ip and port form our srevver.py 

client.connect((ADDS,PORT))
#recive the messeges
while True:

  message=client.recv(255)
  print(message.decode("utf-8"))
