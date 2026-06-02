# Dev App Distribué — Démo TCP & UDP

Démonstration des communications réseau TCP et UDP en Python, avec observation des échanges via `tcpdump`.

---

## Prérequis

- Python 3.x
- `tcpdump` installé (`sudo apt install tcpdump` ou `sudo dnf install tcpdump`)

---

## Lancer les serveurs et clients

Chaque test nécessite **deux terminaux** : un pour le serveur, un pour le client.

### TCP (port 5001)

**Terminal 1 — Serveur TCP :**
```bash
python tcp_server.py
```

**Terminal 2 — Client TCP :**
```bash
python tcp_client.py
```

**Résultat attendu côté serveur :**
```
[TCP] Serveur en écoute sur 127.0.0.1:5001
[TCP] Connexion acceptée de ('127.0.0.1', xxxxx)
[TCP] Reçu de ('127.0.0.1', xxxxx): 'Bonjour serveur TCP'
[TCP] Reçu de ('127.0.0.1', xxxxx): 'Message fiable et ordonné'
[TCP] Reçu de ('127.0.0.1', xxxxx): 'Au revoir'
[TCP] Déconnexion de ('127.0.0.1', xxxxx)
```

**Résultat attendu côté client :**
```
[TCP] Connecté à 127.0.0.1:5001
[TCP] Envoyé  : 'Bonjour serveur TCP'
[TCP] Réponse : 'ACK: BONJOUR SERVEUR TCP'
[TCP] Envoyé  : 'Message fiable et ordonné'
[TCP] Réponse : 'ACK: MESSAGE FIABLE ET ORDONNÉ'
[TCP] Envoyé  : 'Au revoir'
[TCP] Réponse : 'ACK: AU REVOIR'
[TCP] Socket client fermé.
```

---

### UDP (port 5002)

**Terminal 1 — Serveur UDP :**
```bash
python udp_server.py
```

**Terminal 2 — Client UDP :**
```bash
python udp_client.py
```

**Résultat attendu côté serveur :**
```
[UDP] Serveur en écoute sur 127.0.0.1:5002
[UDP] Reçu de ('127.0.0.1', xxxxx): 'Bonjour serveur UDP'
[UDP] Reçu de ('127.0.0.1', xxxxx): 'Datagramme independant'
[UDP] Reçu de ('127.0.0.1', xxxxx): 'Aucune garantie de livraison'
```

**Résultat attendu côté client :**
```
[UDP] Envoyé  : 'Bonjour serveur UDP'
[UDP] Réponse : 'ECHO: BONJOUR SERVEUR UDP'
[UDP] Envoyé  : 'Datagramme independant'
[UDP] Réponse : 'ECHO: DATAGRAMME INDEPENDANT'
[UDP] Envoyé  : 'Aucune garantie de livraison'
[UDP] Réponse : 'ECHO: AUCUNE GARANTIE DE LIVRAISON'
[UDP] Socket client fermé.
```

---

## Observer les communications avec tcpdump

`tcpdump` capture les paquets en transit sur une interface réseau.  
Ici on écoute sur l'interface **loopback** (`lo`) car le serveur et le client tournent sur la même machine (`127.0.0.1`).

### Capturer le trafic TCP (port 5001)

```bash
sudo tcpdump -i lo -n port 5001 -v
```

Puis lancez le serveur TCP et le client TCP dans d'autres terminaux.

**Options utilisées :**
| Option | Rôle |
|--------|------|
| `-i lo` | Écoute sur l'interface loopback |
| `-n` | Affiche les adresses IP sans résolution DNS |
| `port 5001` | Filtre uniquement le port 5001 |
| `-v` | Mode verbeux (TTL, longueur, flags TCP) |

**Exemple de sortie — handshake TCP :**
```
# Établissement de connexion (3-way handshake)
127.0.0.1.xxxxx > 127.0.0.1.5001: Flags [S],  seq 0          # SYN
127.0.0.1.5001  > 127.0.0.1.xxxxx: Flags [S.], seq 0, ack 1  # SYN-ACK
127.0.0.1.xxxxx > 127.0.0.1.5001: Flags [.],               ack 1  # ACK

# Échange de données
127.0.0.1.xxxxx > 127.0.0.1.5001: Flags [P.], seq 1:20,  ack 1   # PUSH (message)
127.0.0.1.5001  > 127.0.0.1.xxxxx: Flags [P.], seq 1:25, ack 20  # PUSH (réponse ACK)

# Fermeture de connexion (FIN/ACK)
127.0.0.1.xxxxx > 127.0.0.1.5001: Flags [F.], seq 20, ack 25     # FIN
127.0.0.1.5001  > 127.0.0.1.xxxxx: Flags [F.], seq 25, ack 21    # FIN-ACK
```

**Flags TCP :**
| Flag | Signification |
|------|---------------|
| `[S]` | SYN — demande de connexion |
| `[S.]` | SYN-ACK — acceptation de connexion |
| `[.]` | ACK — accusé de réception |
| `[P.]` | PUSH+ACK — envoi de données |
| `[F.]` | FIN+ACK — fermeture de connexion |

---

### Capturer le trafic UDP (port 5002)

```bash
sudo tcpdump -i lo -n port 5002 -v
```

Puis lancez le serveur UDP et le client UDP dans d'autres terminaux.

**Exemple de sortie — datagrammes UDP :**
```
127.0.0.1.xxxxx > 127.0.0.1.5002: UDP, length 19   # envoi client
127.0.0.1.5002  > 127.0.0.1.xxxxx: UDP, length 25  # réponse serveur
127.0.0.1.xxxxx > 127.0.0.1.5002: UDP, length 22
127.0.0.1.5002  > 127.0.0.1.xxxxx: UDP, length 28
```

Pas de SYN/FIN : UDP est sans connexion, chaque datagramme est indépendant.

---

### Voir le contenu des messages (données brutes)

Ajoutez `-A` pour afficher le contenu en ASCII :

```bash
sudo tcpdump -i lo -n port 5001 -A
sudo tcpdump -i lo -n port 5002 -A
```

Ajoutez `-X` pour afficher en hexadécimal + ASCII :

```bash
sudo tcpdump -i lo -n port 5001 -X
```

---

### Sauvegarder la capture dans un fichier

```bash
sudo tcpdump -i lo -n port 5001 -w capture_tcp.pcap
sudo tcpdump -i lo -n port 5002 -w capture_udp.pcap
```

Le fichier `.pcap` peut ensuite être ouvert avec **Wireshark** pour une analyse graphique détaillée.

---

## Différences clés TCP vs UDP observables avec tcpdump

| Critère | TCP | UDP |
|---------|-----|-----|
| Établissement de connexion | 3-way handshake (SYN/SYN-ACK/ACK) | Aucun |
| Fermeture de connexion | FIN/ACK échangés | Aucun |
| Accusés de réception | Oui (flag ACK visible) | Non |
| Numéros de séquence | Oui (`seq`, `ack`) | Non |
| En-tête visible | Flags, seq, ack, win | Juste longueur (`length`) |
| Garantie de livraison | Oui | Non |
