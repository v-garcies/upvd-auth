# Créer le venv dans le dossier courant
python3 -m venv venv

# Activer le venv
source venv/bin/activate

# Ton prompt devrait maintenant afficher (venv)
# Installer les dépendances
pip install requests

# Pour désactiver le venv quand tu as fini
deactivate


python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt

```

**Structure de ton projet :**
```
upvd-auth/
├── venv/              # (ajouté au .gitignore)
├── upvd_auth.py       # Ton script
├── .gitignore         # Important !
└── requirements.txt   # Liste des dépendances

