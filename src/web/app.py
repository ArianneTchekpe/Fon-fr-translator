"""
Application Streamlit principale
"""
import streamlit as st
import sys
import os

# Ajouter le chemin src au Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from core.translator import FongbeTranslator
from utils.helpers import format_translation_result, group_phrases_by_length
from datetime import datetime

class FongbeApp:
    """Application principale Fongbé"""
    
    def __init__(self):
        self.translator = FongbeTranslator()
        self._init_session_state()
    
    def _init_session_state(self):
        """Initialise l'état de la session"""
        if 'history' not in st.session_state:
            st.session_state.history = []
        if 'translation_count' not in st.session_state:
            st.session_state.translation_count = 0
        if 'success_count' not in st.session_state:
            st.session_state.success_count = 0
    
    def setup_page_config(self):
        """Configure la page Streamlit"""
        st.set_page_config(
            page_title="Fongbe French Master Translator",
            page_icon="🎓",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    
    def setup_styles(self):
        """Configure les styles CSS"""
        st.markdown("""
        <style>
            .main { background: #f8f9fa; }
            .header { 
                background: linear-gradient(135deg, #1a365d 0%, #2d74da 100%);
                color: white;
                padding: 3rem 2rem;
                border-radius: 0 0 20px 20px;
                margin-bottom: 2rem;
            }
            .card {
                background: white;
                border-radius: 15px;
                padding: 2rem;
                margin: 1rem 0;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                border: 1px solid #e1e5e9;
            }
            .result-success {
                background: linear-gradient(135deg, #00b4d8 0%, #0077b6 100%);
                color: white;
                border-radius: 12px;
                padding: 1.5rem;
                margin: 1rem 0;
            }
            .phrase-chip {
                background: #e3f2fd;
                color: #1976d2;
                padding: 0.5rem 1rem;
                border-radius: 20px;
                margin: 0.2rem;
                display: inline-block;
                border: 2px solid #bbdefb;
                cursor: pointer;
                transition: all 0.2s ease;
            }
            .phrase-chip:hover {
                background: #bbdefb;
                transform: scale(1.05);
            }
        </style>
        """, unsafe_allow_html=True)
    
    def render_header(self):
        """Affiche l'en-tête de l'application"""
        st.markdown("""
        <div class="header">
            <h1 style="text-align: center; margin: 0; font-size: 2.8rem;">🎓 French-Fon Translator</h1>
            <p style="text-align: center; margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9;">
                Fongbe Master Translator is a professional translation system for the Fon language**, 
    a major language of the Republic of Benin in West Africa. This application enables bidirectional translation between **French** and **Fon**, 
    contributing to the preservation and promotion of this important African language. Fon is spoken by several million people in Benin and throughout the diaspora
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    def render_sidebar(self):
        """Affiche la sidebar avec statistiques et phrases"""
        with st.sidebar:
            st.markdown("### 📊 Tableau de Bord")
            
            stats = self.translator.dictionary.stats
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Traductions FR→FON", stats['fr_to_fon_count'])
            with col2:
                st.metric("Traductions FON→FR", stats['fon_to_fr_count'])
            
            st.metric("Traductions effectuées", st.session_state.translation_count)
            st.metric("Taux de succès", 
                     f"{(st.session_state.success_count/st.session_state.translation_count*100):.1f}%" 
                     if st.session_state.translation_count > 0 else "0%")
            
            st.markdown("---")
            st.markdown("### 🗂️ Phrases par Catégorie")
            
            categories = self.translator.get_categories()
            for category, phrases in categories.items():
                with st.expander(f"📁 {category} ({len(phrases)})"):
                    for phrase in phrases:
                        if st.button(phrase, key=f"cat_{phrase}", use_container_width=True):
                            st.session_state.french_input = phrase
                            st.rerun()
    
    def render_translation_interface(self):
        """Affiche l'interface de traduction principale"""
        col1, col2 = st.columns(2)
        
        with col1:
            self._render_french_to_fongbe()
        
        with col2:
            self._render_fongbe_to_french()
    
    def _render_french_to_fongbe(self):
        """Affiche l'interface FR → FON"""
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🇫🇷 → 🔤 Français → Fongbé")
        
        french_input = st.text_area(
            "Texte en français:",
            height=120,
            placeholder="Exemple: Bonjour, comment ça va ?",
            key="french_input"
        )
        
        if st.button("🎯 Traduire vers Fongbé", key="fr_to_fon", use_container_width=True):
            self._handle_translation(french_input, 'fr_to_fon')
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    def _render_fongbe_to_french(self):
        """Affiche l'interface FON → FR"""
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🔤 → 🇫🇷 Fongbé → Français")
        
        fon_input = st.text_area(
            "Texte en Fongbé:",
            height=120,
            placeholder="Exemple: azǎn ɖagbe",
            key="fon_input"
        )
        
        if st.button("🎯 Traduire vers Français", key="fon_to_fr", use_container_width=True):
            self._handle_translation(fon_input, 'fon_to_fr')
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    def _handle_translation(self, text: str, direction: str):
        """Gère une demande de traduction"""
        if not text.strip():
            st.warning("⚠️ Veuillez entrer du texte à traduire")
            return
        
        st.session_state.translation_count += 1
        
        with st.spinner("🔍 Traduction en cours..."):
            result = self.translator.translate(text, direction)
        
        if result['success']:
            st.session_state.success_count += 1
            self._display_success_result(result)
        else:
            self._display_error_result(text)
        
        self._add_to_history(text, result, direction)
    
    def _display_success_result(self, result: dict):
        """Affiche un résultat de traduction réussi"""
        translation_display = format_translation_result(result)
        
        st.markdown(f"""
        <div class="result-success">
            <h4 style="margin: 0; color: white;">✅ Traduction trouvée</h4>
            <p style="font-size: 1.4rem; font-weight: bold; margin: 1rem 0;">{translation_display}</p>
            <p style="opacity: 0.9; font-size: 0.9rem; margin: 0;">
                Méthode: {result['method']} • {datetime.now().strftime('%H:%M:%S')}
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    def _display_error_result(self, text: str):
        """Affiche un message d'erreur de traduction"""
        st.error(f"❌ Traduction non disponible pour: '{text}'")
        
        # Suggestions
        st.info("💡 Essayez une de ces phrases:")
        suggestions = list(self.translator.get_available_phrases('fr_to_fon'))[:5]
        for suggestion in suggestions:
            if st.button(suggestion, key=f"sugg_{suggestion}"):
                st.session_state.french_input = suggestion
                st.rerun()
    
    def _add_to_history(self, text: str, result: dict, direction: str):
        """Ajoute une traduction à l'historique"""
        history_item = {
            'timestamp': datetime.now().strftime("%H:%M:%S"),
            'direction': direction,
            'source': text,
            'result': result['translation'] if result['success'] else "Non trouvée",
            'success': result['success']
        }
        
        st.session_state.history.insert(0, history_item)
        
        # Garder seulement les 20 dernières entrées
        if len(st.session_state.history) > 20:
            st.session_state.history = st.session_state.history[:20]
    
    def render_history(self):
        """Affiche l'historique des traductions"""
        st.markdown("---")
        st.markdown("### 📖 Historique des Traductions")
        
        if not st.session_state.history:
            st.info("🗒️ Aucune traduction dans l'historique")
            return
        
        for i, item in enumerate(st.session_state.history[:10]):
            with st.expander(f"{item['timestamp']} - {item['direction']} - {'✅' if item['success'] else '❌'}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Source:** {item['source']}")
                with col2:
                    st.write(f"**Résultat:** {item['result']}")
    
    def run(self):
        """Lance l'application"""
        self.setup_page_config()
        self.setup_styles()
        self.render_header()
        self.render_sidebar()
        self.render_translation_interface()
        self.render_history()

def main():
    """Point d'entrée principal"""
    app = FongbeApp()
    app.run()

if __name__ == "__main__":
    main()