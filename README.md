# vps-state

Snapshots et états historisés d'un VPS auto-hébergé (Ubuntu, Docker, systemd).

## Objectif

Conserver des points de restauration et suivre l'évolution de la configuration
d'un serveur dédié : services actifs, conteneurs, timers, ressources.

## Contenu

- `codeur-sent.json` — liste d'identifiants de messages suivis (état de synchro)
- `tests/` — tests de validation des fichiers d'état

## Usage

```bash
python3 -m pytest tests/ -v
```

## Licence

MIT
