"""
Serveur TCP : démo cours Dev App Distribué
Les 5 étapes d'un serveur TCP sont clairement numérotées ci-dessous.
"""
import socket

HOST = "127.0.0.1"
PORT = 5001

def main():
    # ETAPE 0 : crer l socket (IPv4 + TCP)
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # ETAPE 1 : BIND : attacher le socket à une adresse + un por
    srv.bind((HOST, PORT))

    # ETAPE 2 : LISTEN : passer en mode ecoute (backlog = 5)
    srv.listen(5)
    print(f"[TCP] Serveur en écoute sur {HOST}:{PORT}")

    try:
        while True:
            # ETAPE 3 : ACCEPT : attendre un client (handshake SYN/SYN-ACK/ACK)
            conn, addr = srv.accept()
            print(f"[TCP] Connexion acceptée de {addr}")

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
    finally:
        # ETAPE 5 bis : fermer le socket serveur à l'arrêt
        srv.close()
        print("[TCP] Socket serveur fermé.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[TCP] Serveur arrêté.")
