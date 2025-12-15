"""
Moteur de traduction Fongbé intelligent
"""
import re
from typing import Dict, Optional
from .dictionary import DictionaryManager

class FongbeTranslator:
    """Moteur principal de traduction Fongbé"""
    
    def __init__(self, dictionary_path: str = None):
        self.dictionary = DictionaryManager(dictionary_path)
        self._setup_patterns()
    
    def _setup_patterns(self) -> None:
        """Configure les patterns de reconnaissance"""
        self.patterns = {
            'name': r"je m'appelle (.+)",
            'age': r"j'ai (\d+) ans",
            'city': r"j'habite à (.+)",
            'country': r"je viens de (.+)",
            'profession': r"je travaille comme (.+)"
        }
    
    def translate(self, text: str, direction: str = 'fr_to_fon') -> Dict:
        """
        Traduit un texte avec gestion intelligente
        
        Args:
            text: Texte à traduire
            direction: Direction de traduction ('fr_to_fon' ou 'fon_to_fr')
        
        Returns:
            Dict contenant le résultat et les métadonnées
        """
        if not text or not text.strip():
            return self._create_result(None, "empty_input")
        
        text_clean = text.strip()
        
        # Traduction directe
        direct_translation = self.dictionary.get_translation(text_clean, direction)
        if direct_translation:
            return self._create_result(direct_translation, "exact_match")
        
        # Gestion des patterns spéciaux
        pattern_result = self._handle_special_patterns(text_clean, direction)
        if pattern_result:
            return pattern_result
        
        # Recherche de correspondances partielles
        partial_matches = self.dictionary.search_partial_matches(text_clean, direction)
        if partial_matches:
            best_match = partial_matches[0]  # Prend la première correspondance
            return self._create_result(best_match[1], "partial_match")
        
        return self._create_result(None, "not_found")
    
    def _handle_special_patterns(self, text: str, direction: str) -> Optional[Dict]:
        """Gère les patterns spéciaux avec variables"""
        if direction == 'fr_to_fon':
            # Pattern: Je m'appelle [Nom]
            name_match = re.match(self.patterns['name'], text.lower())
            if name_match:
                name = name_match.group(1)
                translation = f"nyikɔ ce wɛ nyi {name}"
                return self._create_result(translation, "pattern_name")
            
            # Pattern: J'ai [age] ans
            age_match = re.match(self.patterns['age'], text.lower())
            if age_match:
                age = age_match.group(1)
                translation = f"un ɖó xwè {age}"
                return self._create_result(translation, "pattern_age")
            
            # Pattern: J'habite à [ville]
            city_match = re.match(self.patterns['city'], text.lower())
            if city_match:
                city = city_match.group(1)
                translation = f"un nɔ nɔ {city} mɛ"
                return self._create_result(translation, "pattern_city")
        
        return None
    
    def _create_result(self, translation: Optional[str], method: str) -> Dict:
        """Crée un résultat structuré"""
        success = translation is not None
        
        return {
            'success': success,
            'translation': translation,
            'method': method,
            'timestamp': self._get_timestamp()
        }
    
    def _get_timestamp(self) -> str:
        """Retourne un timestamp formaté"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_available_phrases(self, direction: str) -> list:
        """Retourne les phrases disponibles pour une direction"""
        if direction == 'fr_to_fon':
            return list(self.dictionary.fr_to_fon.keys())
        else:
            return list(self.dictionary.fon_to_fr.keys())
    
    def get_categories(self) -> Dict[str, list]:
        """Retourne les phrases organisées par catégorie"""
        return self.dictionary.get_phrases_by_category()