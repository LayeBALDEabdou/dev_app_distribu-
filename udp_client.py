"""
Client UDP : démo cours Dev App Distribué
Les 4 étapes d'un client UDP sont clairement numérotées ci-dessous.
Pas de connect() : on envoie directement avec sendto().
"""
import socket

HOST = "127.0.0.1"
PORT = 5002

def main():
    # ETAPE 0 : créer le socket (IPv4 + UDP)
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(2.0)   # aucune retransmission automatique en UDP

    messages = [
        "Bonjour serveur UDP",
        "Datagramme independant",
        "Aucune garantie de livraison",
    ]

    try:
        for msg in messages:
            # ETAPE 1 : SENDTO : envoyer un datagramme à (HOST, PORT)
            s.sendto(msg.encode("utf-8"), (HOST, PORT))
            print(f"[UDP] Envoyé  : {msg!r}")

            # ETAPE 2 : RECVFROM : attendre la réponse (ou timeout)
            try:
                data, _ = s.recvfrom(1024)
                print(f"[UDP] Réponse : {data.decode('utf-8')!r}")
            except socket.timeout:
                print("[UDP] Timeout : datagramme probablement perdu")
    finally:
        # ETAPE 3 : CLOSE : libérer le socket client
        s.close()
        print("[UDP] Socket client fermé.")

if __name__ == "__main__":
    main()
