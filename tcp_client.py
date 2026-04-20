"""
Client TCP : démo cours Dev App Distribué
Les 4 étapes d'un client TCP sont clairement numérotées ci-dessous.
"""
import socket

HOST = "127.0.0.1"
PORT = 5001

def main():
    # ETAPE 0 : créer le socket (IPv4 + TCP)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # ETAPE 1 : CONNECT : se connecter au serveur (handshake SYN/SYN-ACK/ACK)
    s.connect((HOST, PORT))
    print(f"[TCP] Connecté à {HOST}:{PORT}")

    messages = [
        "Bonjour serveur TCP",
        "Message fiable et ordonné",
        "Au revoir",
    ]

    try:
        # ETAPE 2 : SEND : envoyer des octets au serveur
        # ETAPE 3 : RECV : recevoir la réponse du serveur
        for msg in messages:
            s.sendall(msg.encode("utf-8"))
            reponse = s.recv(1024).decode("utf-8")
            print(f"[TCP] Envoyé  : {msg!r}")
            print(f"[TCP] Réponse : {reponse!r}")
    finally:
        # ETAPE 4 : CLOSE : fermer la connexion (FIN/ACK)
        s.close()
        print("[TCP] Socket client fermé.")

if __name__ == "__main__":
    main()
