import socket
from Crypto.Cipher import AES

HOST = "0.0.0.0"
PORT = 4433

AES_KEY = b"0123456789abcdef0123456789abcdef"

def unpad_pkcs7(data: bytes) -> bytes:
    pad_len = data[-1]
    return data[:-pad_len]

def decrypt_payload(hex_payload: str) -> str:
    ciphertext = bytes.fromhex(hex_payload.strip())
    cipher = AES.new(AES_KEY, AES.MODE_ECB)
    plaintext_padded = cipher.decrypt(ciphertext)
    plaintext = unpad_pkcs7(plaintext_padded)
    return plaintext.decode("utf-8", errors="ignore")

print("=" * 60)
print("SERVER DISERTATIE - AES-256-ECB DECRYPT")
print(f"Ascult pe portul {PORT}")
print("=" * 60)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)

    while True:
        conn, addr = server.accept()

        print("\n" + "=" * 60)
        print(f"[CLIENT CONECTAT] {addr}")

        data = conn.recv(4096)

        if data:
            hex_payload = data.decode("utf-8", errors="ignore")
            print("[CIPHERTEXT HEX PRIMIT]")
            print(hex_payload)

            try:
                plaintext = decrypt_payload(hex_payload)
                print("\n[PAYLOAD DECRIPTAT AES-256-ECB]")
                print(plaintext)

                conn.sendall(b"AES_SERVER_ACK_OK")
            except Exception as e:
                print(f"[EROARE DECRIPTARE] {e}")
                conn.sendall(b"AES_DECRYPT_ERROR")

        conn.close()
        print("[CONEXIUNE INCHISA]")
        print("=" * 60)