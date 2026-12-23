import os, sys, socket, base64, select
from urllib.parse import urlparse, unquote
target_host, target_port = sys.argv[1], int(sys.argv[2])
proxy = urlparse(os.environ.get('https_proxy') or os.environ.get('HTTPS_PROXY') or '')
if not proxy.hostname:
    sys.exit('no proxy configured')
s = socket.create_connection((proxy.hostname, proxy.port or 3128), timeout=15)
req = f"CONNECT {target_host}:{target_port} HTTP/1.1\r\nHost: {target_host}:{target_port}\r\n"
if proxy.username:
    cred = f"{unquote(proxy.username)}:{unquote(proxy.password or '')}"
    req += "Proxy-Authorization: Basic " + base64.b64encode(cred.encode()).decode() + "\r\n"
req += "\r\n"
s.sendall(req.encode())
buf = b""
while b"\r\n\r\n" not in buf:
    chunk = s.recv(4096)
    if not chunk:
        sys.exit('proxy closed')
    buf += chunk
head, _, rest = buf.partition(b"\r\n\r\n")
if b" 200" not in head.split(b"\r\n")[0]:
    sys.stderr.write(head.decode(errors='replace') + "\n")
    sys.exit(1)
to_stdout = bytearray(rest)
to_sock = bytearray()
s.setblocking(False)
os.set_blocking(0, False)
os.set_blocking(1, False)
stdin_open = True
while True:
    rlist = []
    wlist = []
    if stdin_open and len(to_sock) < 262144:
        rlist.append(0)
    if len(to_stdout) < 262144:
        rlist.append(s)
    if to_sock:
        wlist.append(s)
    if to_stdout:
        wlist.append(1)
    if not rlist and not wlist:
        break
    r, w, _ = select.select(rlist, wlist, [], 60)
    if not r and not w:
        break
    if 0 in r:
        try:
            data = os.read(0, 65536)
        except BlockingIOError:
            data = None
        if data == b"":
            stdin_open = False
            if not to_sock:
                try: s.shutdown(socket.SHUT_WR)
                except OSError: pass
        elif data:
            to_sock += data
    if s in r:
        try:
            data = s.recv(65536)
        except BlockingIOError:
            data = None
        if data == b"":
            break
        elif data:
            to_stdout += data
    if s in w and to_sock:
        try:
            n = s.send(to_sock)
            del to_sock[:n]
        except BlockingIOError:
            pass
    if 1 in w and to_stdout:
        try:
            n = os.write(1, to_stdout)
            del to_stdout[:n]
        except BlockingIOError:
            pass
# flush remaining stdout
os.set_blocking(1, True)
if to_stdout:
    os.write(1, to_stdout)
