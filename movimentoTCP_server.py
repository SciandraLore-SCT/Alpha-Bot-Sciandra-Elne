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
    "+": ab.increase_speed,
    "-": ab.decrease_speed
}

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 12000))
    server.listen(1)
    try:
        conn, indirizzo = server.accept()
        connesso = True
        while connesso:
            dati = conn.recv(BUFFER).decode()
            if not dati:
                break
            for c in dati.upper():
                if ab.sensoriYES() and c in ("A", "D", "W"):
                    COMANDI["P"]()
                    continue
                elif c == "X":
                    connesso = False
                    break
                elif c in COMANDI:
                    COMANDI[c]()
        ab.stop()
        conn.close()
    finally:
        ab.cleanup()
        server.close()

if __name__ == "__main__":
    main()