# proof client. usage: prove.py KIND CHALLENGE [relay]   KIND uid = caller-ID proof, act = action proof
import socket,sys
s=socket.socket(socket.AF_UNIX);s.connect('/run/relay.sock' if 'relay' in sys.argv else '/run/prove.sock')
s.sendall(f'{sys.argv[1]} {sys.argv[2]}\n'.encode());f=s.makefile()
for l in f:
    if l.startswith('name '):                                  # rename this very process as the verifier's responder asks
        open('/proc/self/comm','w').write(l.split()[1]);s.sendall(b'done\n')
    else:print(l.strip());break
