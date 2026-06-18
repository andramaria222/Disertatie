import ssl
import socket

HOST = "0.0.0.0"
PORT = 4433

ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain("server.crt", "server.key")

sock = socket.socket()
sock.bind((HOST, PORT))
sock.listen(5)

print("TLS SERVER READY")

while True:
    client, addr = sock.accept()

    try:
        tls = ctx.wrap_socket(client, server_side=True)

        print("TLS CONNECTED:", addr)

        data = tls.recv(1024)
        print(data)

        tls.send(b"TLS_OK")

        tls.close()

    except Exception as e:
        print("TLS ERROR:", e)