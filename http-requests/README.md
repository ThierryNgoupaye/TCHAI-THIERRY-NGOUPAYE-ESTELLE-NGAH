# Tchai — Tests HTTP dans PyCharm

Ce dossier couvre les sept routes du backend, avec une seconde inscription facultative pour disposer d'un destinataire de test.

1. Copier ce dossier à la racine du projet (par exemple `http-requests/`).
2. Démarrer Flask (`python -m backend.main` depuis la racine du projet).
3. Ouvrir un fichier `.http` et sélectionner l'environnement `local` dans la liste « Run with ».
4. Exécuter `01-register.http` et `02-register-receiver.http` si les comptes n'existent pas déjà. Si un compte existe, utiliser ses identifiants de connexion ; une nouvelle inscription peut retourner 409.
5. Vérifier les `id_user` retournés par les inscriptions (ou les IDs des comptes existants). Adapter `sender_id` et `receiver_id` dans `http-client.env.json` : 1 et 2 sont des exemples, pas des IDs garantis.
6. Exécuter `03-login.http` : le JWT est sauvegardé dans `client.global` sous le nom `access_token`. Les cinq requêtes protégées réutilisent automatiquement ce token. Relancer le login si le JWT expire (15 minutes dans la configuration proposée) ou si l'IDE est redémarré.
7. Consulter le solde, créditer le compte, effectuer un transfert, puis consulter les historiques (fichiers 04 à 08).

Pour consulter uniquement les transactions reçues, dans le fichier 07 utiliser `GET {{base_url}}/transactions?receiver_id={{sender_id}}`. Pour celles émises, utiliser `GET {{base_url}}/transactions?sender_id={{sender_id}}`. Les deux filtres ensemble sont une conjonction. Le fichier 08 retourne tout l'historique du compte authentifié, pas celui de toute la plateforme.

Les fichiers contiennent des assertions de statut HTTP (et de présence de token/tableau selon la route). Une exécution de crédit ou de transfert modifie réellement la base de test : ne pas relancer ces requêtes par inadvertance. Les mots de passe inclus sont fictifs, destinés exclusivement aux comptes locaux de test. Pour de véritables secrets, utiliser `http-client.private.env.json` et l'exclure de Git. Ne pas versionner les réponses HTTP contenant des JWT (notamment `../../.idea/httpRequests`).

Les routes ont été vérifiées dans les controllers précédemment fournis ; l'exécution réelle dans PyCharm et contre votre serveur local reste à faire.

# Tchai V1: Attaquer une transaction (script attack_v1)

[2026-12-14 10:58:21:179] Connected
[2026-12-14 10:58:21:346] main> UPDATE transactions
                            SET amount = 200.00
                            WHERE id_transaction= 'ac9f6b61-8cc8-474b-b911-71f025e8b226'
[2026-12-14 10:58:21:359] 1 row affected in 13 ms
