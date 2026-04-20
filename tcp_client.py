"""
Client TCP — démo cours Dev App Distribué
Étapes : création socket -> connect (handshake 3 voies) -> send/recv -> close
"""
import socket

HOST = "127.0.0.1"
PORT = 5001

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))          # déclenche SYN / SYN-ACK / ACK
        print(f"[TCP] Connecté à {HOST}:{PORT}")

        messages = [
            "Bonjour serveur TCP",
            "Message fiable et ordonné",
            "Au revoir",
        ]
        for msg in messages:
            s.sendall(msg.encode("utf-8"))
            reponse = s.recv(1024).decode("utf-8")
            print(f"[TCP] Envoyé  : {msg!r}")
            print(f"[TCP] Réponse : {reponse!r}")
        # close() -> FIN / ACK : fermeture propre de la connexion

if __name__ == "__main__":
    main()
