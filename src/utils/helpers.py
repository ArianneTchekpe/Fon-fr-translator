"""
Fonctions utilitaires pour l'application
"""
import re
from typing import List

def clean_text(text: str) -> str:
    """Nettoie et normalise le texte"""
    if not text:
        return ""
    
    # Supprime les espaces multiples et normalise
    cleaned = re.sub(r'\s+', ' ', text.strip())
    return cleaned

def format_translation_result(result: dict) -> str:
    """Formate le résultat de traduction pour l'affichage"""
    if not result.get('success'):
        return "❌ Traduction non disponible"
    
    translation = result.get('translation', '')
    method = result.get('method', 'unknown')
    
    method_icons = {
        'exact_match': '🎯',
        'partial_match': '🔍', 
        'pattern_name': '👤',
        'pattern_age': '🎂',
        'pattern_city': '🏠'
    }
    
    icon = method_icons.get(method, '💡')
    return f"{icon} {translation}"

def group_phrases_by_length(phrases: List[str], max_group_size: int = 10) -> List[List[str]]:
    """Groupe les phrases par longueur pour un affichage optimal"""
    if not phrases:
        return []
    
    sorted_phrases = sorted(phrases, key=len)
    groups = []
    current_group = []
    
    for phrase in sorted_phrases:
        if len(current_group) >= max_group_size:
            groups.append(current_group)
            current_group = []
        current_group.append(phrase)
    
    if current_group:
        groups.append(current_group)
    
    return groups