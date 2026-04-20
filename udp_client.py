"""
Client UDP — démo cours Dev App Distribué
Pas de connect(), on envoie directement avec sendto().
On met un timeout car si le datagramme se perd, recvfrom() bloquerait.
"""
import socket

HOST = "127.0.0.1"
PORT = 5002

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(2.0)   # aucune retransmission automatique en UDP

        messages = [
            "Bonjour serveur UDP",
            "Datagramme independant",
            "Aucune garantie de livraison",
        ]
        for msg in messages:
            s.sendto(msg.encode("utf-8"), (HOST, PORT))
            print(f"[UDP] Envoyé  : {msg!r}")
            try:
                data, _ = s.recvfrom(1024)
                print(f"[UDP] Réponse : {data.decode('utf-8')!r}")
            except socket.timeout:
                print("[UDP] Timeout : datagramme probablement perdu")

if __name__ == "__main__":
    main()
