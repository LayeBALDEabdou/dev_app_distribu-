"""
Client UDP : démo cours Dev App Distribué
Les 4 étapes d'un client UDP sont clairement numérotées ci-dessous.
Pas de connect() : on envoie directement avec sendto().
"""
import socket

HOST = "127.0.0.1"
PORT = 5002


class UDPClient:
    def __init__(self, host=HOST, port=PORT, timeout=2.0):
        self.host = host
        self.port = port
        # ETAPE 0 : créer le socket (IPv4 + UDP)
        self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.s.settimeout(timeout)  # aucune retransmission automatique en UDP

    def envoyer_et_recevoir(self, message):
        # ETAPE 1 : SENDTO : envoyer un datagramme à (HOST, PORT)
        self.s.sendto(message.encode("utf-8"), (self.host, self.port))
        print(f"[UDP] Envoyé  : {message!r}")

        # ETAPE 2 : RECVFROM : attendre la réponse (ou timeout)
        try:
            data, _ = self.s.recvfrom(1024)
            print(f"[UDP] Réponse : {data.decode('utf-8')!r}")
        except socket.timeout:
            print("[UDP] Timeout : datagramme probablement perdu")

    def fermer(self):
        # ETAPE 3 : CLOSE : libérer le socket client
        self.s.close()
        print("[UDP] Socket client fermé.")

    def demarrer(self, messages):
        try:
            for msg in messages:
                self.envoyer_et_recevoir(msg)
        finally:
            self.fermer()


if __name__ == "__main__":
    client = UDPClient()
    print("[UDP] Tapez vos messages (Ctrl+C ou ligne vide pour quitter)")
    try:
        while True:
            msg = input("[UDP] > ")
            if not msg:
                break
            client.envoyer_et_recevoir(msg)
    except KeyboardInterrupt:
        pass
    finally:
        client.fermer()
