# Autonomous Data Analyst

Assistant intelligent pour l'analyse automatique de données.

## Fonctionnalités

- **Analyse automatique**: Statistiques, corrélations, anomalies
- **Interface conversationnelle**: Questions en langage naturel
- **Visualisations interactives**: Graphiques Plotly
- **Génération de rapports**: PDF et PowerPoint

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Utilisation

1. Chargez vos données (CSV, Excel, Google Sheets)
2. Explorez les analyses dans les onglets
3. Posez des questions à l'assistant IA
4. Générez des rapports professionnels

## Technologies

Streamlit, Pandas, NumPy, Plotly, Scikit-learn, SciPy

## Architecture

```
├── app.py                      # Application principale
├── requirements.txt            # Dépendances
└── modules/
    ├── data_loader.py          # Chargement
    ├── data_analyzer.py        # Analyse
    ├── visualizer.py           # Visualisations
    ├── conversational_agent.py # Agent IA
    └── report_generator.py     # Rapports
```
