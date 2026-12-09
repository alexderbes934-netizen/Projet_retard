# 01 — DHCP avec Kea

Guide de documentation du serveur DHCP IPv4 Kea sur Debian 13.

## Paquets

Paquets utilisés dans l'environnement :
- `kea-common`
- `kea-dhcp4-server`

Le binaire du serveur DHCPv4 est généralement situé dans `/usr/sbin/kea-dhcp4`.

## Installation

```bash
apt update
apt install kea-common kea-dhcp4-server -y
```

## Configuration

Le fichier de configuration DHCPv4 habituel est :

```
/etc/kea/kea-dhcp4.conf
```

Vérifier sa présence avant de le modifier :

```bash
ls -l /etc/kea/
```

Tester la syntaxe lorsque le fichier de configuration existe :

```bash
/usr/sbin/kea-dhcp4 -t /etc/kea/kea-dhcp4.conf
```

> Dans les essais précédents, le test a renvoyé « Unable to open file /etc/kea/kea-dhcp4.conf ». Il faut donc vérifier/créer le fichier de configuration avant de considérer le service comme opérationnel.

## Réservation DHCP

Une réservation associe une adresse IPv4 fixe à l'identifiant matériel du client (adresse MAC). Exemple de MAC utilisée pendant les essais : `D0:39:57:E5:4E:BD`.

Ne publiez une adresse IP ou une MAC réelle que si vous acceptez qu'elle soit visible publiquement. Ajoutez la réservation dans la section `reservations` du sous-réseau correspondant, après avoir défini une configuration cohérente.

## Vérification et capture

Pour repérer les échanges DHCP (Discover, Offer, Request, Acknowledge) :

```bash
ip -br address
sudo tshark -i ens18 -f "udp port 67 or udp port 68"
```

Dans Wireshark, filtre d'affichage :

```
bootp
```

Sur les versions récentes, le protocole peut aussi être nommé DHCP.

## À compléter

- Sous-réseau, masque et plage d'adresses réellement utilisés.
- Routeur et serveurs DNS distribués.
- Configuration Kea validée.
- Méthode de démarrage et état systemd.
- Résultat d'une capture DORA.
- Particularités du commutateur virtuel Hyper-V.
