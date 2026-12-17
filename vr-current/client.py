import socket
from pynput import keyboard

IP = "AB43"
PORTA = 12000
TASTI = ("W", "A", "S", "D", "+", "-")
TASTO_USCITA_PROGRAMMA = "X"
BUFFER = 1024
N_TENTATIVI_LOGIN = 3

def premiTasti(premuti, s):
    s.sendall(TASTO_USCITA_PROGRAMMA.encode())
    print("> comincia a muoverti!")
    while True:
        def on_press(key):
            c = getattr(key, "char", None)
            if c is None:
                return
            c = c.upper()
            if c in TASTI and c not in premuti:
                premuti.add(c)
                s.sendall(c.encode())
            elif c == TASTO_USCITA_PROGRAMMA:
                s.sendall(c.encode())
                return False

        def on_release(key):
            c = getattr(key, "char", None)
            if c is None:
                return
            c = c.upper()
            if c in premuti:
                premuti.discard(c)
                s.sendall("P".encode())

        with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
            listener.join()

def autenticazione(s):
    for tentativo in range(N_TENTATIVI_LOGIN, 0, -1):
        print(f"> restano {tentativo} tentativi")
        nome = input("> nome utente: ")
        psw = input("> password utente: ")

        s.sendall(f"{nome}\n{psw}".encode())
        risposta = s.recv(BUFFER).decode()

        if risposta == "s":
            print("> autenticazione riuscita!")
            return True
        print("> login fallito, username o password sbagliati...")
    return False



def main():
    s = socket.create_connection((IP, PORTA))
    premuti = set()

    if autenticazione(s):
        premiTasti(premuti, s)

    s.close()


    

if __name__ == "__main__":
    main()