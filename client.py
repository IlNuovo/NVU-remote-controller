import socket

HOST = '127.0.0.1'
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    while True:
        cmd = input("Inserisci comando: ")
        s.send(cmd.encode())

        data = s.recv(1024)
        print("Risposta:", data.decode())