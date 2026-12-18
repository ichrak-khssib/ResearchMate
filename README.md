# 📚 ResearchMate – Assistant Intelligent pour la Recherche Scientifique

**ResearchMate** est un assistant intelligent basé sur l'intelligence artificielle, conçu pour aider les étudiants et les chercheurs à comprendre, analyser et comparer efficacement des articles scientifiques.

L'application combine l'extraction de texte à partir de fichiers PDF, la recherche d'informations et les grands modèles de langage (LLM) afin de générer des résumés, répondre aux questions, comparer des articles scientifiques et produire des synthèses bibliographiques complètes.

---

## 🎯 Objectifs du Projet

L'objectif principal de ResearchMate est de simplifier le processus d'analyse de la littérature scientifique en proposant une plateforme intelligente capable de :

- Extraire et traiter les informations contenues dans des documents scientifiques au format PDF.
- Générer des résumés structurés d'articles scientifiques.
- Identifier les problématiques de recherche, les objectifs, les méthodologies, les contributions et les résultats.
- Répondre aux questions en se basant sur le contenu des articles scientifiques importés.
- Comparer plusieurs articles scientifiques et mettre en évidence leurs similitudes et leurs différences.
- Générer des synthèses bibliographiques complètes.
- Fournir des références aux sources afin de permettre aux utilisateurs d'identifier l'origine des informations.

## ✨ Fonctionnalités Principales

### 1. Importation de Plusieurs Fichiers PDF

- Importer plusieurs documents scientifiques au format PDF.
- Extraire le texte de chaque document.
- Afficher les informations relatives aux documents, notamment le nombre de pages et de segments de texte (chunks).

### 2. Résumé d'Articles Scientifiques

Générer des résumés structurés comprenant :

- Problématique de recherche.
- Objectifs.
- Méthodologie.
- Contributions principales.
- Résultats et conclusions.
- Limites de l'étude.

### 3. Système Intelligent de Questions-Réponses (RAG)

- Poser des questions concernant les articles scientifiques importés.
- Récupérer les segments de texte pertinents à l'aide d'une approche de recherche basée sur TF-IDF et la similarité cosinus.
- Générer des réponses contextuelles à l'aide du modèle de langage Gemini.
- Afficher les informations relatives aux sources, notamment les noms des articles et les numéros de page.

### 4. Comparaison d'Articles Scientifiques

Comparer au moins deux articles scientifiques selon les critères suivants :

- Problématiques et objectifs de recherche.
- Approches méthodologiques.
- Contributions principales.
- Résultats expérimentaux.
- Similitudes et différences.
- Limites des études.

### 5. Synthèse de la Littérature Scientifique

Générer une synthèse complète combinant les informations issues de plusieurs articles scientifiques, comprenant :

- Contexte de recherche.
- Problématiques et objectifs de recherche.
- Approches méthodologiques.
- Principaux résultats et contributions.
- Similitudes et différences.
- Lacunes de recherche et limites.
- Synthèse scientifique globale.
- Perspectives futures.

### 6. Téléchargement des Résultats

Télécharger la synthèse de la littérature scientifique générée au format Markdown.

---

## 🏗️ Architecture du Système

ResearchMate adopte une architecture simplifiée de génération augmentée par récupération d'informations (*Retrieval-Augmented Generation – RAG*).

Le système est composé des étapes suivantes :

1. **Importation des PDF :** L'utilisateur importe un ou plusieurs articles scientifiques.
2. **Extraction du texte :** PyMuPDF extrait le texte page par page.
3. **Segmentation du texte :** Le texte extrait est divisé en segments plus petits avec chevauchement.
4. **Représentation du texte :** Une approche personnalisée de type TF-IDF permet de créer des représentations numériques des segments de texte.
5. **Recherche d'informations :** La similarité cosinus permet d'identifier les segments les plus pertinents par rapport à la question de l'utilisateur.
6. **Construction du contexte :** Les segments récupérés sont regroupés avec les noms des articles et les références aux pages correspondantes.
7. **Génération par LLM :** Gemini génère des réponses et des analyses scientifiques à partir du contexte récupéré.
8. **Présentation des résultats :** Streamlit affiche les résultats générés à travers une interface interactive.

### Flux de l'Architecture

```text
       Articles Scientifiques PDF
                  |
                  v
          Extraction du Texte
              (PyMuPDF)
                  |
                  v
          Segmentation du Texte
         (Stratégie de Chevauchement)
                  |
                  v
       Représentation de type TF-IDF
                  |
                  v
          Recherche par Similarité
          (Similarité Cosinus)
                  |
                  v
         Segments de Texte Pertinents
                  |
                  v
          Construction du Contexte
                  |
                  v
             API Gemini LLM
                  |
                  v
        Résultats de Recherche Générés
                  |
                  v
          Interface Streamlit
```

---

## 🛠️ Technologies Utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation principal |
| Streamlit | Développement de l'application web interactive |
| PyMuPDF | Extraction du texte à partir des fichiers PDF |
| Google Gemini API | Génération et analyse de texte par intelligence artificielle |
| Représentation de type TF-IDF | Représentation et recherche de texte |
| Similarité cosinus | Identification des segments de texte pertinents |
| Python-dotenv | Gestion des variables d'environnement |

### Approche d'Intelligence Artificielle

ResearchMate utilise un grand modèle de langage pré-entraîné (*Large Language Model – LLM*) via l'API Gemini, associé à un mécanisme de récupération d'informations.

Le projet n'entraîne pas un LLM à partir de zéro et n'effectue pas de *fine-tuning*. Il utilise plutôt des extraits pertinents des articles scientifiques récupérés comme contexte afin de générer des réponses fondées sur les documents importés.

---

## 📁 Structure du Projet

```text
ResearchMate/
│
├── app.py
├── test_gemini.py
├── .env
├── .gitignore
├── README.md
│
├── assets/
│   ├── background.jpg
│   ├── snoopy.png
│   └── snoopy1.webp
│
├── src/
│   ├── pdf_processor.py
│   ├── text_processor.py
│   ├── embedding_processor.py
│   ├── llm_processor.py
│   └── summary_processor.py
│
└── data/
    └── uploaded_papers/
```

### Principaux Modules

- **app.py :** Application principale Streamlit et interface utilisateur.
- **pdf_processor.py :** Extraction du texte à partir des documents PDF.
- **text_processor.py :** Division du texte extrait en segments avec chevauchement.
- **embedding_processor.py :** Implémentation de la représentation du texte et de la recherche basée sur la similarité.
- **llm_processor.py :** Gestion du système de questions-réponses à l'aide de l'API Gemini.
- **summary_processor.py :** Implémentation du résumé, de la comparaison des articles et de la synthèse bibliographique.

---

## ⚙️ Installation et Configuration

### 1. Cloner le Dépôt

```bash
git clone https://github.com/ichrak-khssib/ResearchMate.git
cd ResearchMate
```

### 2. Créer un Environnement Virtuel

```bash
python -m venv venv
```

Activer l'environnement virtuel :

**Windows PowerShell :**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS :**

```bash
source venv/bin/activate
```

### 3. Installer les Dépendances

```bash
python -m pip install streamlit pymupdf python-dotenv google-genai
```

### 4. Configurer la Clé API Gemini

Créer un fichier `.env` à la racine du projet :

```env
GEMINI_API_KEY=your_gemini_api_key
```

Remplacer `your_gemini_api_key` par votre propre clé API Gemini.

**Important :** Ne publiez jamais votre clé API et n'ajoutez jamais votre fichier `.env` à GitHub.

### 5. Lancer l'Application

```bash
streamlit run app.py
```

L'application s'ouvrira dans votre navigateur.

---

## 🎥 Démonstration du Projet

Regardez la vidéo de démonstration pour découvrir les principales fonctionnalités de ResearchMate, notamment le résumé d'articles scientifiques, le système intelligent de questions-réponses, la comparaison d'articles et la synthèse bibliographique.

[▶ Voir la démonstration de ResearchMate](https://drive.google.com/file/d/17mFQO4dXSUloTK8kyprsC-Z4r8QRoHnc/view?usp=sharing)

---

## 🚀 Améliorations Futures

Les améliorations envisagées comprennent :

- Intégration d'embeddings sémantiques pour améliorer la pertinence de la recherche.
- Intégration d'une base de données vectorielle telle que ChromaDB.
- Amélioration des citations et de la validation des références bibliographiques.
- Exportation des rapports aux formats PDF et DOCX.
- Prise en charge de formats de documents supplémentaires.
- Amélioration de l'analyse scientifique multilingue.

---

## 🎓 Informations sur le Projet

**Nom du projet :** ResearchMate – Assistant Intelligent pour la Recherche Scientifique

**Type de projet :** Projet académique individuel

**Cours :** Intelligence Artificielle Avancée (*Advanced Artificial Intelligence*)

**Établissement :** École Nationale des Sciences et Technologies Avancées de Borj Cédria (ENSTAB)

**Année universitaire :** 2026–2027

**Encadrante :** Amira Echtioui