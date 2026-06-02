"""
Serveur UDP : démo cours Dev App Distribué
Les 4 étapes d'un serveur UDP sont clairement numérotées ci-dessous.
Pas de listen() ni accept() : UDP est sans connexion.
"""
import socket

HOST = "127.0.0.1"
PORT = 5002


class UDPServer:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        # ETAPE 0 : créer le socket (IPv4 + UDP)
        self.srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def lier(self):
        # ETAPE 1 : BIND : attacher le socket à une adresse + un port
        self.srv.bind((self.host, self.port))
        print(f"[UDP] Serveur en écoute sur {self.host}:{self.port}")

    def demarrer(self):
        self.lier()
        try:
            while True:
                # ETAPE 2 : RECVFROM : recevoir un datagramme + adresse expéditeur
                data, addr = self.srv.recvfrom(1024)
                message = data.decode("utf-8")
                print(f"[UDP] Reçu de {addr}: {message!r}")

                # ETAPE 3 : SENDTO : répondre à l'expéditeur (pas de connexion)
                reply = f"ECHO: {message.upper()}"
                self.srv.sendto(reply.encode("utf-8"), addr)
        finally:
            # ETAPE 4 : CLOSE : libérer le socket serveur
            self.srv.close()
            print("[UDP] Socket serveur fermé.")


if __name__ == "__main__":
    server = UDPServer()
    try:
        server.demarrer()
    except KeyboardInterrupt:
        print("\n[UDP] Serveur arrêté.")
