"""
Autonomous Data Analyst - Application principale
Analyse automatique de données avec interface conversationnelle
"""

import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Configuration de la page
st.set_page_config(
    page_title="Autonomous Data Analyst",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS personnalisé pour améliorer le design
st.markdown("""
<style>
    /* Style général */
    .main {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        background-attachment: fixed;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.98) 0%, rgba(248, 250, 252, 0.98) 100%);
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        margin: 1rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Titre principal */
    h1 {
        background: linear-gradient(135deg, #00d4ff 0%, #0099ff 50%, #0066ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5rem !important;
        font-weight: 900 !important;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.8s ease-out;
        text-shadow: 0 4px 20px rgba(0, 153, 255, 0.3);
    }
    
    h3 {
        color: #4a5568;
        text-align: center;
        font-weight: 400;
        margin-bottom: 2rem;
    }
    
    /* Cards stylisées */
    .stMetric {
        background: linear-gradient(135deg, #0099ff 0%, #0066ff 100%);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0, 102, 255, 0.4);
        color: white !important;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .stMetric:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 15px 40px rgba(0, 153, 255, 0.5);
    }
    
    .stMetric label {
        color: rgba(255, 255, 255, 0.9) !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
    }
    
    .stMetric [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
    }
    
    /* Boutons */
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.9rem 2.5rem;
        font-weight: 700;
        font-size: 1.1rem;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 8px 25px rgba(0, 153, 255, 0.4);
        width: 100%;
        border: 2px solid rgba(255, 255, 255, 0.3);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        transform: translateY(-4px) scale(1.05);
        box-shadow: 0 15px 40px rgba(0, 212, 255, 0.6);
        background: linear-gradient(135deg, #0099ff 0%, #00d4ff 100%);
        border-color: rgba(255, 255, 255, 0.5);
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 1rem;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label {
        color: white !important;
    }
    
    [data-testid="stSidebar"] .stRadio > label {
        color: white !important;
        font-weight: 600;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f7fafc;
        border-radius: 10px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        background-color: white;
        border: 2px solid transparent;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
        color: white !important;
        border-color: #00d4ff;
        box-shadow: 0 4px 15px rgba(0, 153, 255, 0.3);
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #edf2f7;
    }
    
    /* DataFrames */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    }
    
    /* Messages d'alerte */
    .stAlert {
        border-radius: 10px;
        border-left: 4px solid;
        animation: slideInRight 0.5s ease-out;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #f7fafc;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background-color: #edf2f7;
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background-color: white;
        border-radius: 10px;
        padding: 1rem;
        border: 2px dashed #cbd5e0;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #667eea;
        background-color: #f7fafc;
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.8;
        }
    }
    
    /* Chat messages */
    .stChatMessage {
        background-color: #f7fafc;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        animation: slideInRight 0.3s ease-out;
    }
    
    /* Info boxes */
    .info-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        border-left: 4px solid #667eea;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
    }
    
    /* Progress bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
</style>
""", unsafe_allow_html=True)

# Importation des modules
from modules.data_loader import DataLoader
from modules.data_analyzer import DataAnalyzer
from modules.visualizer import Visualizer
from modules.report_generator import ReportGenerator
from modules.conversational_agent import ConversationalAgent
from modules.upload_interface import show_upload_interface

# Initialisation de la session
if 'data' not in st.session_state:
    st.session_state.data = None
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'analysis_complete' not in st.session_state:
    st.session_state.analysis_complete = False
if 'upload_step' not in st.session_state:
    st.session_state.upload_step = 1
if 'show_welcome' not in st.session_state:
    st.session_state.show_welcome = True

def main():
    """Fonction principale de l'application"""
    
    # Masquer la sidebar complètement
    st.markdown("""
    <style>
        [data-testid="stSidebar"] {
            display: none;
        }
        section[data-testid="stSidebar"] {
            display: none !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # En-tête avec animation
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="font-size: 3.5rem; margin-bottom: 0.5rem;">Autonomous Data Analyst</h1>
        <p style="font-size: 1.3rem; color: #718096; font-weight: 300;">Votre assistant intelligent pour l'analyse de données</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    # Workflow: Accueil → Upload → Analyse
    if st.session_state.show_welcome and st.session_state.data is None:
        # Page d'accueil avec bouton "Commencer"
        show_welcome_page()
    elif st.session_state.data is None:
        # Page d'upload
        show_upload_interface()
    elif st.session_state.data is not None and st.session_state.analyzer is not None:
        
        # Onglets principaux
        tab1, tab2, tab3, tab4 = st.tabs([
            "Vue d'ensemble",
            "Analyse détaillée",
            "Assistant conversationnel",
            "Rapport"
        ])
        
        with tab1:
            show_overview()
        
        with tab2:
            show_detailed_analysis()
        
        with tab3:
            show_conversational_interface()
        
        with tab4:
            show_report_generation()

def show_welcome_page():
    """Page d'accueil avec bouton Commencer"""
    
    # Conteneur centré
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Hero section
        st.markdown("""
        <div style="text-align: center; margin-bottom: 3rem;">
            <h1 style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 50%, #0066ff 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       font-size: 3.5rem; margin-bottom: 1rem; font-weight: 900;
                       text-shadow: 0 4px 20px rgba(0, 153, 255, 0.3);">
                Analysez vos données en quelques clics
            </h1>
            <p style="color: #2d3748; font-size: 1.4rem; line-height: 1.8; margin-bottom: 3rem; font-weight: 500;">
                Transformez vos données brutes en insights actionnables grâce à l'intelligence artificielle.
                <br><span style="color: #00d4ff; font-weight: 600;">Aucune compétence technique requise.</span>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Bouton Commencer géant
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        with col_btn2:
            if st.button("Commencer l'analyse", use_container_width=True, type="primary"):
                st.session_state.show_welcome = False
                st.rerun()
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Features en grille
        st.markdown("""
        <div style="margin-top: 4rem;">
            <h3 style="text-align: center; color: #4a5568; margin-bottom: 3rem; font-size: 1.5rem;">Ce que vous pouvez faire</h3>
        </div>
        """, unsafe_allow_html=True)
    
    # Grille de features sur toute la largeur
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 153, 255, 0.15) 100%); 
                    padding: 2.5rem 1.5rem; border-radius: 20px; text-align: center; 
                    box-shadow: 0 8px 25px rgba(0, 153, 255, 0.2); height: 280px;
                    transition: all 0.4s ease; border: 2px solid rgba(0, 212, 255, 0.3);">
            <h3 style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       margin-bottom: 1rem; font-size: 1.3rem; font-weight: 700;">Analyse automatique</h3>
            <p style="color: #4a5568; line-height: 1.6; font-size: 0.95rem;">
                Détection automatique des tendances, corrélations et anomalies dans vos données
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 153, 255, 0.15) 100%); 
                    padding: 2.5rem 1.5rem; border-radius: 20px; text-align: center; 
                    box-shadow: 0 8px 25px rgba(0, 153, 255, 0.2); height: 280px;
                    transition: all 0.4s ease; border: 2px solid rgba(0, 212, 255, 0.3);">
            <h3 style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       margin-bottom: 1rem; font-size: 1.3rem; font-weight: 700;">Agent IA conversationnel</h3>
            <p style="color: #4a5568; line-height: 1.6; font-size: 0.95rem;">
                Posez des questions en langage naturel et obtenez des réponses instantanées
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 153, 255, 0.15) 100%); 
                    padding: 2.5rem 1.5rem; border-radius: 20px; text-align: center; 
                    box-shadow: 0 8px 25px rgba(0, 153, 255, 0.2); height: 280px;
                    transition: all 0.4s ease; border: 2px solid rgba(0, 212, 255, 0.3);">
            <h3 style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       margin-bottom: 1rem; font-size: 1.3rem; font-weight: 700;">Visualisations interactives</h3>
            <p style="color: #4a5568; line-height: 1.6; font-size: 0.95rem;">
                Graphiques dynamiques et tableaux de bord pour explorer vos données
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 153, 255, 0.15) 100%); 
                    padding: 2.5rem 1.5rem; border-radius: 20px; text-align: center; 
                    box-shadow: 0 8px 25px rgba(0, 153, 255, 0.2); height: 280px;
                    transition: all 0.4s ease; border: 2px solid rgba(0, 212, 255, 0.3);">
            <h3 style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       margin-bottom: 1rem; font-size: 1.3rem; font-weight: 700;">Rapports professionnels</h3>
            <p style="color: #4a5568; line-height: 1.6; font-size: 0.95rem;">
                Génération automatique de rapports détaillés prêts à partager
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Section "Comment ça marche"
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(248, 250, 252, 0.95) 100%);
                    padding: 3rem; border-radius: 25px; 
                    box-shadow: 0 15px 50px rgba(0, 153, 255, 0.2); margin-top: 3rem;
                    border: 2px solid rgba(0, 212, 255, 0.2);">
            <h2 style="text-align: center; background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       margin-bottom: 3rem; font-size: 2rem; font-weight: 800;">En 3 étapes simples</h2>
            <div style="display: grid; gap: 2rem;">
                <div style="display: flex; align-items: center; gap: 1.5rem;">
                    <div style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%); 
                                width: 70px; height: 70px; border-radius: 50%; 
                                display: flex; align-items: center; justify-content: center; 
                                color: white; font-size: 2rem; font-weight: bold; flex-shrink: 0;
                                box-shadow: 0 8px 20px rgba(0, 153, 255, 0.4);">1</div>
                    <div>
                        <h4 style="color: #4a5568; margin-bottom: 0.5rem; font-size: 1.2rem;">Chargez vos données</h4>
                        <p style="color: #718096; margin: 0;">CSV, Excel ou Google Sheets - Glissez-déposez simplement</p>
                    </div>
                </div>
                <div style="display: flex; align-items: center; gap: 1.5rem;">
                    <div style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%); 
                                width: 70px; height: 70px; border-radius: 50%; 
                                display: flex; align-items: center; justify-content: center; 
                                color: white; font-size: 2rem; font-weight: bold; flex-shrink: 0;
                                box-shadow: 0 8px 20px rgba(0, 153, 255, 0.4);">2</div>
                    <div>
                        <h4 style="color: #4a5568; margin-bottom: 0.5rem; font-size: 1.2rem;">L'IA analyse automatiquement</h4>
                        <p style="color: #718096; margin: 0;">Détection des patterns, corrélations et anomalies en quelques secondes</p>
                    </div>
                </div>
                <div style="display: flex; align-items: center; gap: 1.5rem;">
                    <div style="background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%); 
                                width: 70px; height: 70px; border-radius: 50%; 
                                display: flex; align-items: center; justify-content: center; 
                                color: white; font-size: 2rem; font-weight: bold; flex-shrink: 0;
                                box-shadow: 0 8px 20px rgba(0, 153, 255, 0.4);">3</div>
                    <div>
                        <h4 style="color: #4a5568; margin-bottom: 0.5rem; font-size: 1.2rem;">Explorez avec l'agent IA</h4>
                        <p style="color: #718096; margin: 0;">Posez des questions, générez des rapports, exportez vos insights</p>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def show_overview():
    """Affiche la vue d'ensemble des données"""
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: #667eea; font-size: 2rem;">Vue d'ensemble des données</h2>
    </div>
    """, unsafe_allow_html=True)
    
    analyzer = st.session_state.analyzer
    quality = analyzer.check_data_quality()
    
    # Métriques principales en haut
    st.markdown("### Métriques clés")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total lignes", 
            f"{st.session_state.data.shape[0]:,}",
            delta=None
        )
    
    with col2:
        st.metric(
            "Colonnes", 
            st.session_state.data.shape[1],
            delta=None
        )
    
    with col3:
        missing_pct = quality['missing_percentage']
        st.metric(
            "Données manquantes",
            f"{missing_pct:.1f}%",
            delta=f"-{missing_pct:.1f}%" if missing_pct > 0 else "0%",
            delta_color="inverse"
        )
    
    with col4:
        score = quality['quality_score']
        st.metric(
            "Score qualité",
            f"{score:.0f}/100",
            delta=f"+{score-70:.0f}" if score > 70 else f"{score-70:.0f}"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Aperçu des données avec style
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                padding: 1.5rem; border-radius: 12px; margin: 1rem 0;">
        <h3 style="color: #667eea; margin-bottom: 1rem;">Aperçu des données</h3>
    </div>
    """, unsafe_allow_html=True)
    st.dataframe(st.session_state.data.head(10), use_container_width=True, height=400)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Statistiques de base
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                    padding: 1.5rem; border-radius: 12px; margin-bottom: 1rem;">
            <h3 style="color: #667eea; margin-bottom: 1rem;">Statistiques descriptives</h3>
        </div>
        """, unsafe_allow_html=True)
        stats = analyzer.get_basic_statistics()
        st.dataframe(stats, use_container_width=True, height=400)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                    padding: 1.5rem; border-radius: 12px; margin-bottom: 1rem;">
            <h3 style="color: #667eea; margin-bottom: 1rem;">Qualité des données</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Jauge de qualité visuelle
        if score >= 90:
            color = "#10b981"
            status = "Excellente"
        elif score >= 70:
            color = "#3b82f6"
            status = "Bonne"
        elif score >= 50:
            color = "#f59e0b"
            status = "Moyenne"
        else:
            color = "#ef4444"
            status = "À améliorer"
        
        st.markdown(f"""
        <div style="text-align: center; padding: 1.5rem; background: white; 
                    border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
            <div style="font-size: 2.5rem; font-weight: bold; color: {color}; margin-bottom: 0.5rem;">{score:.0f}</div>
            <div style="color: #718096; font-size: 0.9rem; margin-bottom: 1rem;">sur 100</div>
            <div style="background: {color}; color: white; padding: 0.5rem 1rem; 
                        border-radius: 20px; font-weight: 600;">{status}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Détails de qualité
        st.markdown(f"""
        <div style="background: #f7fafc; padding: 1rem; border-radius: 8px; margin-top: 1rem;">
            <div style="margin-bottom: 0.5rem;">
                <strong>Doublons:</strong> {quality['duplicates']}
            </div>
            <div>
                <strong>Cellules manquantes:</strong> {quality['missing_cells']:,}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if quality['issues']:
            with st.expander("Voir les problèmes détectés", expanded=False):
                for issue in quality['issues']:
                    st.warning(issue)

def show_detailed_analysis():
    """Affiche l'analyse détaillée"""
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: #667eea; font-size: 2rem;">Analyse détaillée</h2>
    </div>
    """, unsafe_allow_html=True)
    
    analyzer = st.session_state.analyzer
    visualizer = Visualizer(st.session_state.data)
    
    # Analyse des corrélations
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                padding: 1.5rem; border-radius: 12px; margin: 1rem 0;">
        <h3 style="color: #667eea; margin-bottom: 0.5rem;">Matrice de corrélation</h3>
        <p style="color: #718096; margin: 0;">Visualisez les relations entre les variables numériques</p>
    </div>
    """, unsafe_allow_html=True)
    
    corr_fig = visualizer.plot_correlation_matrix()
    if corr_fig:
        st.plotly_chart(corr_fig, use_container_width=True, config={'displayModeBar': False})
    
    # Insights sur les corrélations
    correlations = analyzer.get_correlations(threshold=0.5)
    if correlations:
        st.markdown("""
        <div style="background: #f0fdf4; border-left: 4px solid #10b981; 
                    padding: 1rem; border-radius: 8px; margin: 1rem 0;">
            <strong style="color: #059669;">Insight:</strong> 
            <span style="color: #065f46;">{} corrélation(s) significative(s) détectée(s)</span>
        </div>
        """.format(len(correlations)), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Analyse univariée
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                padding: 1.5rem; border-radius: 12px; margin: 1rem 0;">
        <h3 style="color: #667eea; margin-bottom: 0.5rem;">Distributions des variables</h3>
        <p style="color: #718096; margin: 0;">Explorez la distribution de chaque variable numérique</p>
    </div>
    """, unsafe_allow_html=True)
    
    numeric_cols = st.session_state.data.select_dtypes(include=[np.number]).columns.tolist()
    
    if numeric_cols:
        selected_col = st.selectbox(
            "Sélectionner une colonne:", 
            numeric_cols,
            help="Choisissez une variable pour voir sa distribution"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            hist_fig = visualizer.plot_distribution(selected_col)
            if hist_fig:
                st.plotly_chart(hist_fig, use_container_width=True, config={'displayModeBar': False})
        
        with col2:
            box_fig = visualizer.plot_boxplot(selected_col)
            if box_fig:
                st.plotly_chart(box_fig, use_container_width=True, config={'displayModeBar': False})
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Détection d'anomalies
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                padding: 1.5rem; border-radius: 12px; margin: 1rem 0;">
        <h3 style="color: #667eea; margin-bottom: 0.5rem;">Détection d'anomalies</h3>
        <p style="color: #718096; margin: 0;">Identification automatique des valeurs aberrantes</p>
    </div>
    """, unsafe_allow_html=True)
    
    anomalies = analyzer.detect_anomalies()
    
    if anomalies:
        st.markdown(f"""
        <div style="background: #fef3c7; border-left: 4px solid #f59e0b; 
                    padding: 1rem; border-radius: 8px; margin: 1rem 0;">
            <strong style="color: #d97706;">Attention:</strong> 
            <span style="color: #92400e;">{len(anomalies)} anomalie(s) détectée(s)</span>
        </div>
        """, unsafe_allow_html=True)
        
        with st.expander("Voir les détails des anomalies", expanded=True):
            for i, anomaly in enumerate(anomalies, 1):
                st.markdown(f"""
                <div style="background: white; padding: 0.75rem; border-radius: 6px; 
                            margin: 0.5rem 0; border-left: 3px solid #f59e0b;">
                    <strong>{i}.</strong> {anomaly}
                </div>
                """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="background: #f0fdf4; border-left: 4px solid #10b981; 
                    padding: 1rem; border-radius: 8px; margin: 1rem 0;">
            <strong style="color: #059669;">Excellent:</strong> 
            <span style="color: #065f46;">Aucune anomalie majeure détectée dans vos données</span>
        </div>
        """, unsafe_allow_html=True)

def show_conversational_interface():
    """Affiche l'interface conversationnelle"""
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: #667eea; font-size: 2rem;">Assistant conversationnel</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                padding: 1.5rem; border-radius: 12px; margin-bottom: 1.5rem;">
        <h4 style="color: #667eea; margin-bottom: 1rem;">Exemples de questions:</h4>
        <div style="display: grid; gap: 0.5rem;">
            <div style="background: white; padding: 0.75rem; border-radius: 8px; border-left: 3px solid #667eea;">
                "Quelle est la colonne la plus corrélée avec le revenu?"
            </div>
            <div style="background: white; padding: 0.75rem; border-radius: 8px; border-left: 3px solid #667eea;">
                "Montre-moi les tendances principales"
            </div>
            <div style="background: white; padding: 0.75rem; border-radius: 8px; border-left: 3px solid #667eea;">
                "Y a-t-il des valeurs aberrantes?"
            </div>
            <div style="background: white; padding: 0.75rem; border-radius: 8px; border-left: 3px solid #667eea;">
                "Fais-moi un résumé complet"
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Affichage de l'historique
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Input utilisateur
    if prompt := st.chat_input("Posez votre question..."):
        # Ajouter le message utilisateur
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Générer la réponse
        with st.chat_message("assistant"):
            with st.spinner("Analyse en cours..."):
                agent = ConversationalAgent(st.session_state.data, st.session_state.analyzer)
                response = agent.process_query(prompt)
                st.markdown(response)
                
                st.session_state.chat_history.append({"role": "assistant", "content": response})

def show_report_generation():
    """Affiche la génération de rapports"""
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: #667eea; font-size: 2rem;">Génération de rapport</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                padding: 1.5rem; border-radius: 12px; margin-bottom: 1.5rem;">
        <h4 style="color: #667eea; margin-bottom: 0.5rem;">Choisissez votre format</h4>
        <p style="color: #718096; margin: 0;">Générez un rapport professionnel en quelques secondes</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Options de rapport avec des cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: white; padding: 1rem; border-radius: 10px; 
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1); text-align: center; height: 120px;">
            <div style="color: #4a5568; font-weight: 600;">Rapport narratif</div>
            <div style="color: #718096; font-size: 0.85rem;">Analyse détaillée</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: white; padding: 1rem; border-radius: 10px; 
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1); text-align: center; height: 120px;">
            <div style="color: #4a5568; font-weight: 600;">Présentation</div>
            <div style="color: #718096; font-size: 0.85rem;">Format slides</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: white; padding: 1rem; border-radius: 10px; 
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1); text-align: center; height: 120px;">
            <div style="color: #4a5568; font-weight: 600;">Rapport complet</div>
            <div style="color: #718096; font-size: 0.85rem;">Tout inclus</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    report_type = st.radio(
        "Sélectionnez le type de rapport:",
        ["Rapport PDF", "Présentation PowerPoint"],
        horizontal=True
    )
    
    if st.button("Générer le rapport"):
        with st.spinner("Génération du rapport en cours..."):
            generator = ReportGenerator(st.session_state.data, st.session_state.analyzer)
            
            if report_type == "Rapport PDF":
                try:
                    pdf_buffer = generator.generate_pdf_report()
                    st.success("Rapport PDF généré avec succès!")
                    
                    # Téléchargement PDF
                    st.download_button(
                        label="Télécharger le rapport (PDF)",
                        data=pdf_buffer,
                        file_name=f"rapport_analyse_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                        mime="application/pdf"
                    )
                except Exception as e:
                    st.error(f"Erreur lors de la génération du PDF: {str(e)}")
            
            else:  # Présentation PowerPoint
                try:
                    pptx_buffer = generator.generate_pptx_presentation()
                    st.success("Présentation PowerPoint générée avec succès!")
                    
                    # Téléchargement PPTX
                    st.download_button(
                        label="Télécharger la présentation (PPTX)",
                        data=pptx_buffer,
                        file_name=f"presentation_analyse_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pptx",
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
                    )
                except Exception as e:
                    st.error(f"Erreur lors de la génération de la présentation: {str(e)}")

if __name__ == "__main__":
    main()
