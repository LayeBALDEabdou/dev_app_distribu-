"""
Serveur TCP — démo cours Dev App Distribué
- Connecté (orienté connexion) : handshake 3 voies avant tout échange
- Fiable : accusés de réception, retransmission, ordre garanti
- Flux d'octets continu (pas de frontières de message)
"""
import socket

HOST = "127.0.0.1"
PORT = 5001

def main():
    # AF_INET = IPv4, SOCK_STREAM = TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, PORT))           # binding adresse+port
        srv.listen(5)                    # mise en écoute, backlog=5
        print(f"[TCP] Serveur en écoute sur {HOST}:{PORT}")

        while True:
            conn, addr = srv.accept()    # bloque jusqu'à une connexion
            print(f"[TCP] Connexion acceptée de {addr}")
            with conn:
                while True:
                    data = conn.recv(1024)
                    if not data:         # le client a fermé
                        print(f"[TCP] Déconnexion de {addr}")
                        break
                    message = data.decode("utf-8")
                    print(f"[TCP] Reçu de {addr}: {message!r}")
                    reply = f"ACK: {message.upper()}"
                    conn.sendall(reply.encode("utf-8"))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[TCP] Serveur arrêté.")
