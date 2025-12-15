"""
Gestionnaire du dictionnaire Fongbé
"""
import json
import os
from typing import Dict, List, Optional

class DictionaryManager:
    """Gère le chargement et l'accès au dictionnaire Fongbé"""
    
    def __init__(self, dictionary_path: str = None):
        self.dictionary_path = dictionary_path or os.path.join(
            os.path.dirname(__file__), '../data/fongbe_dictionary.json'
        )
        self.fr_to_fon: Dict[str, str] = {}
        self.fon_to_fr: Dict[str, str] = {}
        self._load_dictionary()
    
    def _load_dictionary(self) -> None:
        """Charge le dictionnaire depuis le fichier JSON"""
        try:
            with open(self.dictionary_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.fr_to_fon = data.get('fr_to_fon', {})
            self.fon_to_fr = data.get('fon_to_fr', {})
            
            print(f"✅ Dictionnaire chargé: {len(self.fr_to_fon)} traductions FR→FON, "
                  f"{len(self.fon_to_fr)} traductions FON→FR")
                  
        except FileNotFoundError:
            raise Exception(f"Fichier dictionnaire introuvable: {self.dictionary_path}")
        except json.JSONDecodeError:
            raise Exception("Erreur de format dans le fichier dictionnaire")
    
    def get_translation(self, text: str, direction: str) -> Optional[str]:
        """Retourne la traduction d'un texte"""
        text_lower = text.lower().strip()
        
        if direction == 'fr_to_fon':
            return self.fr_to_fon.get(text_lower)
        elif direction == 'fon_to_fr':
            return self.fon_to_fr.get(text_lower)
        
        return None
    
    def search_partial_matches(self, text: str, direction: str) -> List[str]:
        """Recherche des correspondances partielles"""
        text_lower = text.lower()
        matches = []
        
        if direction == 'fr_to_fon':
            source_dict = self.fr_to_fon
        else:
            source_dict = self.fon_to_fr
        
        for phrase, translation in source_dict.items():
            if text_lower in phrase or text_lower in translation:
                matches.append((phrase, translation))
        
        return matches
    
    def get_phrases_by_category(self) -> Dict[str, List[str]]:
        """Organise les phrases par catégories thématiques"""
        categories = {
            "Salutations": ["bonjour", "bonsoir", "bonne nuit", "au revoir", "à bientôt"],
            "Politesse": ["merci", "merci beaucoup", "de rien", "s'il vous plaît", "excusez-moi", "pardon"],
            "Réponses": ["oui", "non", "d'accord", "je ne sais pas"],
            "Santé": ["j'ai mal ici", "je suis malade", "docteur", "urgence", "pharmacie"],
            "Nourriture": ["j'ai soif", "c'est délicieux", "de l'eau", "du pain", "du riz"],
            "Directions": ["où est", "à gauche", "à droite", "près d'ici", "loin d'ici"]
        }
        return categories
    
    @property
    def stats(self) -> Dict[str, int]:
        """Retourne les statistiques du dictionnaire"""
        return {
            'fr_to_fon_count': len(self.fr_to_fon),
            'fon_to_fr_count': len(self.fon_to_fr),
            'total_translations': len(self.fr_to_fon) + len(self.fon_to_fr)
        }