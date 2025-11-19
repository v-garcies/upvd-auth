# UPVD Authentification

Script d'authentification automatique pour le portail captif de l'Université de Perpignan (UPVD).

## Installation

### 1. Cloner et installer les dépendances

```bash
# Créer l'environnement virtuel et installer les dépendances
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && deactivate
```

### 2. Configurer les identifiants

Créer un fichier `.env` à la racine du projet :

```bash
cat > .env << 'EOF'
UPVD_EMAIL=votre.email@univ-perp.fr
UPVD_PASSWORD=votre_mot_de_passe
EOF
```

## Utilisation

### Utilisation manuelle

```bash
# Activer le venv et lancer le script
source venv/bin/activate && python init.py && deactivate
```

### Création d'un alias (recommandé)

Pour se connecter rapidement depuis n'importe où dans le terminal :

#### Pour Bash (~/.bashrc ou ~/.bash_profile)

```bash
# Ajouter cette ligne à la fin de votre ~/.bashrc
echo "alias upvd-connect='cd ~/upvd-auth && source venv/bin/activate && python init.py && deactivate'" >> ~/.bashrc

# Recharger la configuration
source ~/.bashrc
```

#### Pour Zsh (~/.zshrc)

```bash
# Ajouter cette ligne à la fin de votre ~/.zshrc
echo "alias upvd-connect='cd ~/upvd-auth && source venv/bin/activate && python init.py && deactivate'" >> ~/.zshrc

# Recharger la configuration
source ~/.zshrc
```

⚠️ **Remplacer** `~/upvd-auth` par le chemin absolu vers votre dossier du projet.

#### Création automatique de l'alias

Pour créer l'alias automatiquement avec le bon chemin :

```bash
# Se placer dans le dossier du projet
cd ~/upvd-auth

# Pour Zsh
echo "alias upvd-connect='cd $(pwd) && source venv/bin/activate && python init.py && deactivate'" >> ~/.zshrc
source ~/.zshrc

# OU pour Bash
echo "alias upvd-connect='cd $(pwd) && source venv/bin/activate && python init.py && deactivate'" >> ~/.bashrc
source ~/.bashrc
```

### Utiliser l'alias

Depuis n'importe où dans votre terminal :

```bash
upvd-connect
```

## Fonctionnalités

- ✅ Détection automatique si déjà connecté
- ✅ Retry automatique jusqu'à 30 tentatives
- ✅ Vérification de la connexion Internet réelle
- ✅ Identifiants sécurisés via `.env`
- ✅ Arrêt automatique dès connexion établie

## Structure du projet

```
upvd-auth/
├── venv/              # Environnement virtuel (non committé)
├── init.py       # Script principal
├── .env               # Identifiants (non committé)
├── .gitignore         # Fichiers à ignorer
├── requirements.txt   # Dépendances Python
└── README.md          # Documentation
```

## Dépendances

- Python 3.7+
- requests==2.31.0
- python-dotenv==1.0.0

## Problèmes courants

**"Variables UPVD_EMAIL et UPVD_PASSWORD manquantes"**
→ Créer le fichier `.env` avec vos identifiants

**"Échec après toutes les tentatives"**
→ Vérifier que vous êtes bien connecté au réseau de l'UPVD (WiFi ou filaire)

**L'alias ne fonctionne pas**
→ Vérifier le chemin absolu dans l'alias et recharger le shell (`source ~/.zshrc` ou `source ~/.bashrc`)

**"Timeout" répétés**
→ Le portail peut être surchargé, le script réessaiera automatiquement

