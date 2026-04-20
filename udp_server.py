"""
Serveur UDP — démo cours Dev App Distribué
- Sans connexion : pas de handshake, pas d'état de session
- Non fiable : aucune garantie de livraison, d'ordre, ni d'unicité
- Orienté datagrammes : chaque recvfrom() renvoie un message complet
- Cas d'usage : DNS, streaming audio/vidéo, jeux en ligne, VoIP
"""
import socket

HOST = "127.0.0.1"
PORT = 5002

def main():
    # AF_INET = IPv4, SOCK_DGRAM = UDP
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as srv:
        srv.bind((HOST, PORT))           # pas de listen() ni accept() en UDP
        print(f"[UDP] Serveur en écoute sur {HOST}:{PORT}")

        while True:
            data, addr = srv.recvfrom(1024)   # reçoit un datagramme + expéditeur
            message = data.decode("utf-8")
            print(f"[UDP] Reçu de {addr}: {message!r}")
            reply = f"ECHO: {message.upper()}"
            srv.sendto(reply.encode("utf-8"), addr)   # pas de "connexion"

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[UDP] Serveur arrêté.")
