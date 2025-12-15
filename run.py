#!/usr/bin/env python3
"""
Lanceur principal de l'application Fongbé Translator
"""
import sys
import os

# Ajouter le chemin src au Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Point d'entrée principal"""
    try:
        from web.app import main as app_main
        print("🚀 Lancement de Fongbe Master Translator...")
        print("📊 Chargement des données Fongbé...")
        app_main()
        
    except ImportError as e:
        print(f"❌ Erreur d'importation: {e}")
        print("💡 Assurez-vous que la structure des dossiers est correcte")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()