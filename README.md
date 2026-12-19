# CALC — Calculateur de position

Calculateur de lot forex pour mobile. Choisis achat ou vente, la paire, le stop loss en pips : il donne le lot à saisir sur MT5.

- Plusieurs comptes (solde, devise, risque en % ou en montant, levier), changement rapide depuis le coin en haut à droite.
- Paires majeures, croisées et XAUUSD.
- Les données restent sur l'appareil.

## Installer l'application sur Android

À chaque envoi de code sur `main`, GitHub construit l'APK tout seul (onglet **Actions**, environ 5 minutes).

1. Ouvre sur le téléphone : https://github.com/ROLANDSISTAIN/CALC/releases/latest
2. Télécharge `Position.apk` et ouvre-le. Android demande d'autoriser l'installation depuis le navigateur, une seule fois.
3. Pour mettre à jour, installe la nouvelle version par-dessus : les données sont conservées.

## Organisation

- `www/` : l'application (page unique `index.html` et polices).
- `capacitor.config.json` : réglages de l'application Android.
- `tools/` : icône et ajustements du projet Android.
- `debug.keystore` : clé de signature fixe (clé de test publique d'Android), pour que les mises à jour s'installent par-dessus.
- `.github/workflows/apk.yml` : la construction de l'APK.
