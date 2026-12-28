import socket,sys
s=socket.socket(socket.AF_UNIX);s.connect('/run/prove.sock');s.sendall(sys.argv[1].encode());print(s.recv(200).decode())
