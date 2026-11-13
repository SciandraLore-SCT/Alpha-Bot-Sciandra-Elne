import socket
from pynput import keyboard

IP = "AB43"
PORTA = 12000
TASTI = ("W", "A", "S", "D", "+", "-")


def main():
    s = socket.create_connection((IP, PORTA))
    premuti = set()

    def on_press(key):
        c = getattr(key, "char", None)
        if c is None:
            return
        c = c.upper()
        if c in TASTI and c not in premuti:
            premuti.add(c)
            s.sendall(c.encode())
        elif c == "X":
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
    s.close()

   
    

if __name__ == "__main__":
    main()