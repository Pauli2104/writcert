# two small root services of the lab. relay: forwards bytes to the responder (confused deputy). diag: runs a shell command built from user input
import socket,sys,os,threading,subprocess as sp
K=sys.argv[1];p=f'/run/{K}.sock';s=socket.socket(socket.AF_UNIX);s.bind(p);os.chmod(p,0o666);s.listen(8)
def pump(a,b):
    try:
        while (d:=a.recv(4096)):b.sendall(d)
        b.shutdown(socket.SHUT_WR)
    except OSError:pass
def one(c):
    if K=='relay':
        t=socket.socket(socket.AF_UNIX);t.connect('/run/prove.sock');threading.Thread(target=pump,args=(c,t),daemon=True).start();pump(t,c)
    else:
        r=sp.run(['bash','-c','echo checking '+c.makefile().readline().strip()],stdout=sp.PIPE,stderr=sp.STDOUT);c.sendall(r.stdout);c.close()
while True:threading.Thread(target=one,args=(s.accept()[0],),daemon=True).start()
