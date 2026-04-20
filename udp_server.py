"""
Serveur UDP : démo cours Dev App Distribué
Les 4 étapes d'un serveur UDP sont clairement numérotées ci-dessous.
Pas de listen() ni accept() : UDP est sans connexion.
"""
import socket

HOST = "127.0.0.1"
PORT = 5002

def main():
    # ETAPE 0 : créer le socket (IPv4 + UDP)
    srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # ETAPE 1 : BIND : attacher le socket à une adresse + un port
    srv.bind((HOST, PORT))
    print(f"[UDP] Serveur en écoute sur {HOST}:{PORT}")

    try:
        while True:
            # ETAPE 2 : RECVFROM : recevoir un datagramme + adresse expéditeur
            data, addr = srv.recvfrom(1024)
            message = data.decode("utf-8")
            print(f"[UDP] Reçu de {addr}: {message!r}")

            # ETAPE 3 : SENDTO : répondre à l'expéditeur (pas de connexion)
            reply = f"ECHO: {message.upper()}"
            srv.sendto(reply.encode("utf-8"), addr)
    finally:
        # ETAPE 4 : CLOSE : libérer le socket serveur
        srv.close()
        print("[UDP] Socket serveur fermé.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[UDP] Serveur arrêté.")
