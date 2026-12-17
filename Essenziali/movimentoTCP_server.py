import socket
import libAB as AB
import db_manager as db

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

def autenticazione(conn):
    while True:
        dati = conn.recv(BUFFER).decode()
        if not dati:
            return False

        nome, psw = dati.split("\n", 1)
        print(f"nome: {nome}\npassword: {psw}\n")
        if db.verifica(nome, psw):
            print("accesso effettuato con:\nnome: {nome}\npassword: {psw}")
            conn.sendall("s".encode())
            return True

        conn.sendall("n".encode())

def movimenti(conn, tastoUscitaProgramma):
    while True:
        dati = conn.recv(BUFFER).decode()
        if not dati:
            return
        for c in dati.upper():
            if ab.sensoriYES() and c in ("A", "D", "W"):
                COMANDI["P"]()
                continue
            elif c == tastoUscitaProgramma:
                connesso = False
                return
            elif c in COMANDI:
                COMANDI[c]()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 12000))
    server.listen(1)
    print("server avviato...")
    try:
        conn, indirizzo = server.accept()
        print("client collegato...")
        connesso = autenticazione(conn)

        if connesso:
            tastoUscitaProgramma = conn.recv(BUFFER).decode()
            movimenti(conn, tastoUscitaProgramma)
        
        ab.stop()
        conn.close()
    finally:
        ab.cleanup()
        server.close()

if __name__ == "__main__":
    main()