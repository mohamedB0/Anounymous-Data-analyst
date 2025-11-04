# 🤖 Autonomous Data Analyst

Un assistant intelligent pour l'analyse automatique de données qui remplace les tâches répétitives d'un analyste humain.

## 🎯 Fonctionnalités

### 📊 Analyse Automatique
- **Chargement de données**: Support CSV, Excel et Google Sheets
- **Détection automatique**: Valeurs manquantes, doublons, anomalies
- **Statistiques descriptives**: Moyennes, médianes, distributions
- **Analyse de corrélations**: Détection des relations entre variables
- **Détection d'anomalies**: Identification des valeurs aberrantes

### 💬 Interface Conversationnelle
Posez des questions en langage naturel:
- "Quelle est la colonne la plus corrélée avec le revenu?"
- "Montre-moi les tendances principales"
- "Y a-t-il des valeurs aberrantes?"
- "Fais-moi un résumé des données"

### 📈 Visualisations Interactives
- Matrices de corrélation
- Distributions et histogrammes
- Boxplots pour détecter les outliers
- Graphiques de séries temporelles
- Scatter plots avec tendances

### 📄 Génération de Rapports
- **Rapports narratifs**: Explications détaillées comme un analyste professionnel
- **Présentations**: Slides automatiques pour vos réunions
- **Rapports complets**: Documentation technique exhaustive

## 🚀 Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de packages Python)

### Étapes d'installation

1. **Cloner ou télécharger le projet**
```bash
cd "c:\Users\lenovo\OneDrive\Bureau\Anounymous data analyst"
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Lancer l'application**
```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse `http://localhost:8501`

## 📖 Guide d'utilisation

### 1. Charger vos données

**Option A: Fichier local**
- Cliquez sur "Fichier local" dans la barre latérale
- Uploadez votre fichier CSV ou Excel
- Cliquez sur "📊 Analyser"

**Option B: Google Sheets**
- Sélectionnez "Google Sheets"
- Collez l'URL de votre feuille (assurez-vous qu'elle est publique)
- Cliquez sur "📊 Analyser"

**Option C: Données d'exemple**
- Sélectionnez "Exemple de données"
- Cliquez sur "📊 Charger l'exemple"

### 2. Explorer les analyses

#### 📊 Vue d'ensemble
- Aperçu des premières lignes
- Statistiques descriptives
- Score de qualité des données
- Problèmes détectés

#### 🔍 Analyse détaillée
- Matrice de corrélation interactive
- Distributions des variables
- Boxplots pour chaque colonne
- Détection d'anomalies

#### 💬 Assistant conversationnel
Posez vos questions en français:
```
"Quelle est la moyenne des ventes?"
"Montre-moi les corrélations fortes"
"Y a-t-il des données manquantes?"
"Quelles sont les tendances principales?"
```

#### 📄 Génération de rapport
- Choisissez le type de rapport
- Cliquez sur "📝 Générer le rapport"
- Téléchargez le résultat en Markdown

## 🏗️ Architecture du projet

```
Anounymous data analyst/
│
├── app.py                          # Application principale Streamlit
├── requirements.txt                # Dépendances Python
├── README.md                       # Documentation
│
└── modules/                        # Modules de l'application
    ├── __init__.py                 # Initialisation du package
    ├── data_loader.py              # Chargement des données
    ├── data_analyzer.py            # Moteur d'analyse
    ├── visualizer.py               # Visualisations Plotly
    ├── conversational_agent.py     # Interface conversationnelle
    └── report_generator.py         # Génération de rapports
```

## 🔧 Modules

### DataLoader
Gère le chargement de différentes sources de données:
- CSV (UTF-8, Latin-1)
- Excel (xlsx, xls)
- Google Sheets
- Nettoyage automatique
- Détection des types de données

### DataAnalyzer
Effectue l'analyse statistique:
- Statistiques descriptives
- Évaluation de la qualité
- Détection d'anomalies (Z-score, Isolation Forest)
- Analyse des corrélations
- Insights automatiques

### Visualizer
Crée des visualisations interactives:
- Heatmaps de corrélation
- Histogrammes et distributions
- Boxplots
- Scatter plots
- Séries temporelles

### ConversationalAgent
Traite les questions en langage naturel:
- Détection d'intention
- Réponses contextuelles
- Suggestions intelligentes

### ReportGenerator
Génère des rapports professionnels:
- Rapports narratifs détaillés
- Présentations (slides)
- Documentation technique

## 📊 Exemples de questions

### Statistiques
- "Quelle est la moyenne de [colonne]?"
- "Montre-moi les statistiques descriptives"
- "Quelle est la médiane des ventes?"

### Corrélations
- "Quelle colonne est la plus corrélée avec le prix?"
- "Montre-moi les corrélations significatives"
- "Y a-t-il des relations entre les variables?"

### Qualité des données
- "Y a-t-il des valeurs manquantes?"
- "Combien de doublons sont présents?"
- "Quel est le score de qualité?"

### Anomalies
- "Détecte les anomalies"
- "Y a-t-il des valeurs aberrantes?"
- "Montre-moi les outliers"

### Résumés
- "Fais-moi un résumé"
- "Quelles sont les tendances principales?"
- "Donne-moi une vue d'ensemble"

## 🎨 Fonctionnalités avancées

### Détection d'anomalies
Utilise deux méthodes complémentaires:
1. **Z-score**: Détection univariée (valeurs > 3 écarts-types)
2. **Isolation Forest**: Détection multivariée (patterns anormaux)

### Analyse de corrélations
- Calcul de la matrice de corrélation complète
- Identification des corrélations significatives
- Classification par force (faible, modérée, forte, très forte)

### Qualité des données
Score calculé sur 100 basé sur:
- Pourcentage de valeurs manquantes
- Nombre de doublons
- Cohérence des types de données

## 🛠️ Technologies utilisées

- **Streamlit**: Interface web interactive
- **Pandas**: Manipulation de données
- **NumPy**: Calculs numériques
- **Plotly**: Visualisations interactives
- **Scikit-learn**: Machine learning (Isolation Forest)
- **SciPy**: Statistiques avancées

## 📝 Format des données

### Fichiers CSV
- Encodage: UTF-8 ou Latin-1
- Séparateur: virgule (,)
- En-têtes: première ligne

### Fichiers Excel
- Formats: .xlsx, .xls
- Feuille: première feuille par défaut

### Google Sheets
- Lien public requis
- Format: URL complète de la feuille

## 🚨 Résolution de problèmes

### L'application ne démarre pas
```bash
# Vérifier l'installation de Streamlit
pip install --upgrade streamlit

# Relancer l'application
streamlit run app.py
```

### Erreur de chargement de fichier
- Vérifiez le format du fichier (CSV, Excel)
- Assurez-vous que le fichier n'est pas corrompu
- Essayez avec l'encodage UTF-8

### Google Sheets ne charge pas
- Vérifiez que le lien est public
- Utilisez le lien complet (pas le lien de partage raccourci)
- Assurez-vous d'avoir une connexion internet

### Erreur de mémoire
- Réduisez la taille du dataset
- Fermez les autres applications
- Augmentez la mémoire disponible

## 🔐 Sécurité et confidentialité

- **Traitement local**: Toutes les données sont traitées localement sur votre machine
- **Pas de stockage cloud**: Aucune donnée n'est envoyée vers des serveurs externes
- **Session temporaire**: Les données sont effacées à la fermeture de l'application

## 🎯 Cas d'usage

### Analyse de ventes
- Identifier les produits les plus performants
- Détecter les tendances saisonnières
- Analyser les corrélations prix-volume

### Analyse RH
- Étudier la satisfaction des employés
- Identifier les facteurs de turnover
- Analyser les performances

### Analyse financière
- Détecter les anomalies dans les transactions
- Analyser les corrélations entre indicateurs
- Générer des rapports automatiques

### Analyse marketing
- Segmentation client
- Analyse de campagnes
- ROI et conversions

## 📈 Améliorations futures

- [ ] Support de bases de données (SQL, MongoDB)
- [ ] Modèles prédictifs automatiques
- [ ] Export PowerPoint natif
- [ ] Analyse de séries temporelles avancée
- [ ] Clustering automatique
- [ ] API REST pour intégration

## 🤝 Contribution

Ce projet est conçu pour être extensible. Pour ajouter de nouvelles fonctionnalités:

1. Créez un nouveau module dans `modules/`
2. Importez-le dans `app.py`
3. Ajoutez l'interface utilisateur correspondante

## 📄 Licence

Ce projet est fourni à des fins éducatives et professionnelles.

## 👨‍💻 Support

Pour toute question ou problème:
- Consultez d'abord ce README
- Vérifiez les messages d'erreur dans l'application
- Testez avec les données d'exemple

## 🎓 Ressources

- [Documentation Streamlit](https://docs.streamlit.io)
- [Documentation Pandas](https://pandas.pydata.org/docs/)
- [Documentation Plotly](https://plotly.com/python/)
- [Scikit-learn](https://scikit-learn.org/stable/)

---

**Autonomous Data Analyst** - Votre assistant intelligent pour l'analyse de données 🚀
