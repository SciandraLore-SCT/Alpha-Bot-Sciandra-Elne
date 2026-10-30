import socket
import Librerie.libAB as AB

ab = AB.AlphaBot()

BUFFER = 1024

COMANDI = {
    "W": ab.forward,
    "S": ab.backward,
    "A": ab.left,
    "D": ab.right,
    "P": ab.stop,
}

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 12000))
    server.listen(1)
    try:
        while True:
            conn, indirizzo = server.accept()
            connesso = True
            while connesso:
                dati = conn.recv(BUFFER).decode()
                if not dati:
                    break
                for c in dati.upper():
                    if c == "X":
                        connesso = False
                        break
                    if c in COMANDI:
                        COMANDI[c]()
            ab.stop()
            conn.close()
    finally:
        ab.cleanup()
        server.close()

if __name__ == "__main__":
    main()