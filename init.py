#!/usr/bin/env python3
import requests
import sys
import time
import os
from dotenv import load_dotenv

class UnivAuthenticator:
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.base_url = "https://controller.access.network"
        self.session = requests.Session()
        
    def is_connected(self):
        """Vérifie si on a accès à Internet"""
        try:
            response = requests.get('http://www.google.com/generate_204', 
                                   timeout=3, 
                                   allow_redirects=False)
            return response.status_code == 204
        except:
            return False
    
    def authenticate(self, max_retries=30):
        """Tente l'authentification avec retry automatique"""
        url = f"{self.base_url}/portal_api.php"
        
        headers = {
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Referer': f'{self.base_url}/111/portal/',
            'X-Requested-With': 'XMLHttpRequest',
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }
        
        payload = {
            'action': 'authenticate',
            'login': self.email,
            'password': self.password,
            'policy_accept': 'true',
            'private_policy_accept': 'true',
            'from_ajax': 'true',
            'wispr_mode': 'false'
        }
        
        for attempt in range(1, max_retries + 1):
            try:
                print(f"Tentative {attempt}/{max_retries}...", end=' ', flush=True)
                
                # Envoyer la requête d'authentification
                response = self.session.post(
                    url, 
                    data=payload, 
                    headers=headers,
                    timeout=10
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Vérifier si l'authentification a bien été acceptée
                    if result.get('step') == 'FEEDBACK' and result.get('type') == 'CONNECT':
                        print("✓ Requête acceptée, vérification...", end=' ', flush=True)
                        
                        # Attendre que le portail active la connexion
                        time.sleep(2)
                        
                        # Vérifier si on a vraiment accès à Internet
                        if self.is_connected():
                            print("✓ Internet OK!")
                            return True
                        else:
                            print("✗ Pas encore d'accès")
                    else:
                        print(f"✗ Réponse: {result.get('step', 'N/A')}")
                else:
                    print(f"✗ HTTP {response.status_code}")
                    
            except requests.exceptions.Timeout:
                print("✗ Timeout")
            except requests.exceptions.RequestException as e:
                print(f"✗ Erreur: {str(e)[:50]}")
            except Exception as e:
                print(f"✗ {str(e)[:50]}")
            
            if attempt < max_retries:
                time.sleep(1)
        
        return False

def main():
    # Charger les variables d'environnement depuis .env
    load_dotenv()
    
    EMAIL = os.getenv('UPVD_EMAIL')
    PASSWORD = os.getenv('UPVD_PASSWORD')
    
    # Vérifier que les credentials sont présents
    if not EMAIL or not PASSWORD:
        print("❌ Erreur: Variables UPVD_EMAIL et UPVD_PASSWORD manquantes dans .env")
        print("\nCrée un fichier .env avec :")
        print("UPVD_EMAIL=ton.email@univ-perp.fr")
        print("UPVD_PASSWORD=ton_mot_de_passe")
        sys.exit(1)
    
    print("🔐 Authentification UPVD...")
    print(f"Utilisateur: {EMAIL}\n")
    
    # Vérifier d'abord si on est déjà connecté
    auth = UnivAuthenticator(EMAIL, PASSWORD)
    if auth.is_connected():
        print("✅ Déjà connecté à Internet!")
        sys.exit(0)
    
    print("📡 Authentification en cours...\n")
    
    if auth.authenticate(max_retries=30):
        print("\n✅ Connexion établie avec succès!")
        sys.exit(0)
    else:
        print("\n❌ Échec après toutes les tentatives")
        sys.exit(1)

if __name__ == "__main__":
    main()
