"""
Serveur TCP : démo cours Dev App Distribué
Les 5 étapes d'un serveur TCP sont clairement numérotées ci-dessous.
"""
import socket
import threading

HOST = "127.0.0.1"
PORT = 5001


class TCPServer:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        # ETAPE 0 : créer le socket (IPv4 + TCP)
        self.srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    def lier_et_ecouter(self, backlog=5):
        # ETAPE 1 : BIND : attacher le socket à une adresse + un port
        self.srv.bind((self.host, self.port))
        # ETAPE 2 : LISTEN : passer en mode écoute (backlog = 5)
        self.srv.listen(backlog)
        print(f"[TCP] Serveur en écoute sur {self.host}:{self.port}")

    def gerer_client(self, conn, addr):
        # ETAPE 4 : RECV / SEND : échanger des octets avec ce client
        while True:
            data = conn.recv(1024)
            if not data:
                break
            message = data.decode("utf-8")
            print(f"[TCP] Reçu de {addr}: {message!r}")
            reply = f"ACK: {message.upper()}"
            conn.sendall(reply.encode("utf-8"))

        # ETAPE 5 : CLOSE : fermer le socket client (FIN/ACK)
        conn.close()
        print(f"[TCP] Déconnexion de {addr}")

    def demarrer(self):
        self.lier_et_ecouter()
        try:
            while True:
                # ETAPE 3 : ACCEPT : attendre un client (handshake SYN/SYN-ACK/ACK)
                conn, addr = self.srv.accept()
                print(f"[TCP] Connexion acceptée de {addr}")
                # ETAPE 3 bis : déléguer ce client à un thread dédié
                thread = threading.Thread(target=self.gerer_client, args=(conn, addr), daemon=True)
                thread.start()
                print(f"[TCP] Thread démarré pour {addr} (actifs : {threading.active_count() - 1})")
        finally:
            # ETAPE 5 bis : fermer le socket serveur à l'arrêt
            self.srv.close()
            print("[TCP] Socket serveur fermé.")


if __name__ == "__main__":
    server = TCPServer()
    try:
        server.demarrer()
    except KeyboardInterrupt:
        print("\n[TCP] Serveur arrêté.")
