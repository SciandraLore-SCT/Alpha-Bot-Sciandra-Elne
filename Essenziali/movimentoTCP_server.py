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
        if db.verifica(nome, psw):
            print("accesso effettuato con:\nnome: {nome}\npassword: {psw}\n")
            conn.sendall("s".encode())
            return True
        print(f"nome: {nome}\npassword: {psw}\n")

        conn.sendall("n".encode())

def movimenti(conn, tastoUscitaProgramma):
    print("-- movimenti avviati --")
    while True:
        dati = conn.recv(BUFFER).decode()
        if not dati:
            return
        for c in dati.upper():
            if (ab.sensoreDX() and c in ("D", "W")) or (ab.sensoreSX() and c in ("A", "W")):
                COMANDI["P"]()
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
    print("-- server avviato --")
    try:
        conn, indirizzo = server.accept()
        print("-- client collegato --")
        connesso = autenticazione(conn)

        if connesso:
            print("-- il client ha fatto l'accesso --")
            tastoUscitaProgramma = conn.recv(BUFFER).decode()
            movimenti(conn, tastoUscitaProgramma)
        ab.stop()
        conn.close()
    finally:
        print("-- chiusura programma --")
        ab.cleanup()
        server.close()

if __name__ == "__main__":
    main()