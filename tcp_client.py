"""
Client TCP : démo cours Dev App Distribué
Les 4 étapes d'un client TCP sont clairement numérotées ci-dessous.
"""
import socket

HOST = "127.0.0.1"
PORT = 5001


class TCPClient:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        # ETAPE 0 : créer le socket (IPv4 + TCP)
        self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def connecter(self):
        # ETAPE 1 : CONNECT : se connecter au serveur (handshake SYN/SYN-ACK/ACK)
        self.s.connect((self.host, self.port))
        print(f"[TCP] Connecté à {self.host}:{self.port}")

    def envoyer_et_recevoir(self, message):
        # ETAPE 2 : SEND : envoyer des octets au serveur
        self.s.sendall(message.encode("utf-8"))
        # ETAPE 3 : RECV : recevoir la réponse du serveur
        reponse = self.s.recv(1024).decode("utf-8")
        print(f"[TCP] Envoyé  : {message!r}")
        print(f"[TCP] Réponse : {reponse!r}")

    def fermer(self):
        # ETAPE 4 : CLOSE : fermer la connexion (FIN/ACK)
        self.s.close()
        print("[TCP] Socket client fermé.")

    def demarrer(self, messages):
        self.connecter()
        try:
            for msg in messages:
                self.envoyer_et_recevoir(msg)
        finally:
            self.fermer()


if __name__ == "__main__":
    client = TCPClient()
    client.connecter()
    print("[TCP] Tapez vos messages (Ctrl+C ou ligne vide pour quitter)")
    try:
        while True:
            msg = input("[TCP] > ")
            if not msg:
                break
            client.envoyer_et_recevoir(msg)
    except KeyboardInterrupt:
        pass
    finally:
        client.fermer()
