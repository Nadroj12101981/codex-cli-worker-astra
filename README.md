# Codex CLI Worker Astra pour Home Assistant

Cette distribution est dérivée du [Worker Codex amont v0.1.88](https://github.com/moryoav/home-assistant-codex/tree/v0.1.88), sous [licence MIT](LICENSE). Elle conserve l’intégration `codex_cli` et initialise GPT-6.2 Astra sur les nouvelles installations. Le choix du modèle reste modifiable et dépend des modèles disponibles pour le compte Codex.

- Home Assistant OS avec Supervisor. L’image `aarch64` est destinée notamment au Home Assistant Green. La même chaîne publie une image `amd64`.
- Une fois les images publiques, ajouter ce dépôt dans la boutique des applications Home Assistant et installer **Codex CLI Worker Astra**.
- Pour une installation sans intégration Codex existante, l’archive de la version contient le composant `codex_cli`. La configuration et le démarrage de l’intégration sont décrits dans la [documentation du Worker](codex-cli-worker/DOCS.md).
- Pour remplacer un Worker existant, suivre la [procédure de migration et de retour arrière](MIGRATION.md).

## Développement

```sh
python3 -m pip install aiohttp flask pyyaml requests websocket-client
python3 -m unittest discover -s codex-cli-worker/tests
python3 scripts/build_hacs_release.py v0.1.90 /tmp/astra-release
```

Le workflow de publication associé au tag `v0.1.90` construit l’archive de l’intégration et les images du Worker. Une installation depuis la boutique exige une image GHCR accessible sans authentification.

## Licence

Le texte et l’attribution d’origine sont conservés dans [LICENSE](LICENSE). Les sources publiques amont et le code de ce dépôt sont distincts des données locales d’une installation.
