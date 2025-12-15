"""
Tests unitaires pour le traducteur Fongbé
"""
import pytest
import sys
import os

# Ajouter le chemin src au Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from core.translator import FongbeTranslator
from core.dictionary import DictionaryManager

class TestDictionaryManager:
    """Tests pour le gestionnaire de dictionnaire"""
    
    def setup_method(self):
        """Setup avant chaque test"""
        self.dict_manager = DictionaryManager('src/data/fongbe_dictionary.json')
    
    def test_dictionary_loading(self):
        """Test du chargement du dictionnaire"""
        assert len(self.dict_manager.fr_to_fon) > 0
        assert len(self.dict_manager.fon_to_fr) > 0
        assert 'bonjour' in self.dict_manager.fr_to_fon
        assert 'azǎn ɖagbe' in self.dict_manager.fon_to_fr
    
    def test_get_translation_exact_match(self):
        """Test de traduction avec correspondance exacte"""
        translation = self.dict_manager.get_translation('bonjour', 'fr_to_fon')
        assert translation == 'azǎn ɖagbe'
        
        translation = self.dict_manager.get_translation('azǎn ɖagbe', 'fon_to_fr')
        assert translation == 'bonjour'
    
    def test_get_translation_nonexistent(self):
        """Test de traduction avec phrase inexistante"""
        translation = self.dict_manager.get_translation('phrase inexistante', 'fr_to_fon')
        assert translation is None
    
    def test_search_partial_matches(self):
        """Test de recherche de correspondances partielles"""
        matches = self.dict_manager.search_partial_matches('merci', 'fr_to_fon')
        assert len(matches) > 0
        assert any('merci' in phrase for phrase, translation in matches)
    
    def test_stats_property(self):
        """Test des statistiques du dictionnaire"""
        stats = self.dict_manager.stats
        assert 'fr_to_fon_count' in stats
        assert 'fon_to_fr_count' in stats
        assert 'total_translations' in stats
        assert stats['total_translations'] == stats['fr_to_fon_count'] + stats['fon_to_fr_count']

class TestFongbeTranslator:
    """Tests pour le moteur de traduction"""
    
    def setup_method(self):
        """Setup avant chaque test"""
        self.translator = FongbeTranslator('src/data/fongbe_dictionary.json')
    
    def test_translate_exact_match(self):
        """Test de traduction avec correspondance exacte"""
        result = self.translator.translate('bonjour', 'fr_to_fon')
        assert result['success'] == True
        assert result['translation'] == 'azǎn ɖagbe'
        assert result['method'] == 'exact_match'
    
    def test_translate_name_pattern(self):
        """Test du pattern 'Je m'appelle [Nom]'"""
        result = self.translator.translate("Je m'appelle Jean", 'fr_to_fon')
        assert result['success'] == True
        assert 'nyikɔ ce wɛ nyi Jean' in result['translation']
        assert result['method'] == 'pattern_name'
    
    def test_translate_age_pattern(self):
        """Test du pattern 'J'ai [age] ans'"""
        result = self.translator.translate("J'ai 25 ans", 'fr_to_fon')
        assert result['success'] == True
        assert 'un ɖó xwè 25' in result['translation']
        assert result['method'] == 'pattern_age'
    
    def test_translate_city_pattern(self):
        """Test du pattern 'J'habite à [ville]'"""
        result = self.translator.translate("J'habite à Paris", 'fr_to_fon')
        assert result['success'] == True
        assert 'un nɔ nɔ Paris mɛ' in result['translation']
        assert result['method'] == 'pattern_city'
    
    def test_translate_not_found(self):
        """Test de traduction non trouvée"""
        result = self.translator.translate('phrase complètement inconnue', 'fr_to_fon')
        assert result['success'] == False
        assert result['method'] == 'not_found'
    
    def test_translate_empty_input(self):
        """Test avec entrée vide"""
        result = self.translator.translate('', 'fr_to_fon')
        assert result['success'] == False
        assert result['method'] == 'empty_input'
    
    def test_get_available_phrases(self):
        """Test de récupération des phrases disponibles"""
        fr_phrases = self.translator.get_available_phrases('fr_to_fon')
        fon_phrases = self.translator.get_available_phrases('fon_to_fr')
        
        assert len(fr_phrases) > 0
        assert len(fon_phrases) > 0
        assert 'bonjour' in fr_phrases
        assert 'azǎn ɖagbe' in fon_phrases
    
    def test_get_categories(self):
        """Test de récupération des catégories"""
        categories = self.translator.get_categories()
        assert isinstance(categories, dict)
        assert 'Salutations' in categories
        assert 'Politesse' in categories
        assert len(categories['Salutations']) > 0

if __name__ == '__main__':
    pytest.main([__file__, '-v'])