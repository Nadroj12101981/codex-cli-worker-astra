# Migrer du Worker Codex 0.1.88 vers Astra

Le Supervisor attribue un identifiant à chaque application à partir de son dépôt et de son slug. Astra et le Worker amont disposent de répertoires persistants distincts. La migration implique les deux applications, alors que le domaine de l’intégration reste `codex_cli`.

## Préparation

1. Créer une sauvegarde chiffrée avec Home Assistant qui couvre le Worker amont et la configuration Home Assistant. Conserver sa clé de récupération hors du dépôt. Vérifier la présence de l’application et de sa configuration dans la sauvegarde.
2. Attendre la fin des tâches et vider la file avant d’arrêter le Worker amont. Installer Astra et le laisser arrêté pendant la copie. Si Astra a déjà été démarré, conserver son état initial dans une sauvegarde séparée. Effectuer l’opération depuis une session d’administration distincte de celle du Worker.
3. Utiliser un accès administrateur local au stockage du Supervisor. Faire correspondre les deux identifiants affichés par le Supervisor à leurs répertoires persistants. Identifier les chemins réels par le montage `/data` de chaque application lorsqu’un accès à l’hôte est disponible. Préserver la sauvegarde amont jusqu’à validation.

## Transfert privé

| Élément | Destination |
| --- | --- |
| `/data/codex-home` | Copier intégralement dans le `/data` d’Astra. Ce dossier contient les sessions, l’authentification Codex, la configuration et les images de conversation. Préserver permissions et propriétaires. |
| `/data/task_index.json` | Copier dans Astra. Il indexe les conversations existantes. |
| `/data/message_queue.json` | Copier si présent après avoir vérifié que la file est vide. |
| `/data/browser-permissions.json` | Copier si présent pour conserver les règles de vérification approuvées. |
| `/data/remote_control_enabled` | Préserver sa présence si la commande à distance était activée. Vérifier la reconnexion après démarrage. |
| Options de l’application | Reporter à l’identique dans l’interface Supervisor, dont le modèle, le bac à sable, le répertoire des tâches et les options de vérification. Le Supervisor régénère `/data/options.json` à partir de ces options. |
| Répertoire des tâches et configuration Home Assistant | Conserver le même montage et le même chemin absolu. Les deux applications accèdent ainsi aux pièces jointes, résultats et conversations archivées depuis leurs chemins d’origine. |
| Jeton interne du Worker | L’intégration provisionne le jeton du nouveau Worker via Supervisor lors de la reconfiguration. |

Les copies contenant l’authentification ou des paramètres privés doivent rester dans le stockage privé de l’administrateur. Effectuer la copie avec les deux applications arrêtées, puis comparer localement l’inventaire et les empreintes des fichiers. Les sockets d’exécution, les caches et les documents téléchargés sont recréés au démarrage.

## Validation et retour arrière

1. Démarrer Astra seul. Ouvrir la configuration de l’intégration Codex existante et utiliser **Reconfigurer** pour découvrir Astra et provisionner son jeton interne.
2. Vérifier le compte Codex connecté, la liste des conversations, l’ouverture d’une ancienne conversation avec ses pièces jointes, puis la reprise avec une demande de lecture seule. Comparer les options et vérifier les règles de navigateur utilisées. Tester la commande à distance si elle était configurée.
3. En cas d’échec, arrêter Astra, redémarrer le Worker amont et reconfigurer l’intégration vers lui. Les données privées de l’ancien Worker restent disponibles. Conserver les nouvelles conversations éventuellement créées sous Astra avant tout retour arrière. Une session Codex expirée ou révoquée par le fournisseur requiert une nouvelle connexion.

### Sélection du modèle et authentification

À partir de la version 0.1.90, les installations neuves sélectionnent GPT‑6.3 Astra. Après une mise à jour, les options et les conversations existantes conservent leur sélection. Choisir `gpt-6.3-astra` dans les options du Worker ou dans la conversation concernée. L’accès effectif dépend du compte OpenAI utilisé.

Si Codex renvoie « 401 Missing bearer or basic authentication » sur `api.openai.com/v1/responses`, vérifier le statut de connexion dans le panneau du Worker Astra. Chaque Worker lit ses propres données dans `/data/codex-home`. Pour un abonnement ChatGPT éligible, reconnecter Astra via le code d’appareil si la session est absente ou expirée. Pour un fournisseur configuré sur l’API OpenAI, vérifier l’authentification de ce fournisseur avec une clé API valide. Le jeton de l’intégration Home Assistant sert à sa communication avec le Worker. Vérifier la connexion avec une nouvelle tâche de lecture seule.
