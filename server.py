import socket
import threading

#server=èquipement 
#creat a server side socket using IPV4 (AF_INET)  /AF=add family and TCP (SOCK_STREAM
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#GET THE IP ADD dynamicly
ADDS=socket.gethostbyname(socket.gethostname())
#print(ADDS)
PORT=12346
server.bind((ADDS,PORT)) 
#BIND our new socket to a tuple 

#put the socket into lisitening mode ffor the connections 
server.listen()

#listen forever to accept any connection
while True:
    #acceper every connection and store pieces of information
    client,client_address=server.accept()
    print(type(client))
    print(client)
    print(type(client_address))
    print(client_address)
    print(f"connect to {client_address}!\n")

#send a messege to the client 
    
    client.send(f"l'amplificateur est={input("donner la valeur de l'amplification")} ".encode("utf-8"))

    client.send(f"la tempèrature est = {input("donner la valeur de la tempèrature")}".encode("utf-8"))
    client.send(f"la puissance est =  {input("donner la valeur de puissance")}".encode("utf-8"))

  
