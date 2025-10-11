import socket

HOST = "127.0.0.1" # localhost
PORT = 65432 # Port to  listen on (non-priv ports are > 1023)


# AF_INET means IPv4
# SOCK_STREAM means it uses TCP
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # bind will attach the HOST and PORT to the currect socket object
    s.bind((HOST,PORT))
    # listen will listen to incoming connection
    s.listen()
    # accept() will return a new socket object in "conn", and addr is a tuple(host,port) for IPv4 connections
    conn, addr = s.accept()
    # the new socket object "conn" will be used" as the previous socket will be used for listening
    with conn:
        print(f"Connected by {addr}")
        # infinite loop over blocking calls
        while True:
            data = conn.recv(1024)
            if not data:
                break
            conn.sendall(data)
