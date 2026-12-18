
# 📚 ResearchMate – AI Scientific Research Assistant

**ResearchMate** is an AI-powered scientific research assistant designed to help students and researchers understand, analyze, and compare scientific papers efficiently.

The application combines PDF text extraction, information retrieval, and Large Language Models (LLMs) to provide summaries, answer questions, compare research papers, and generate comprehensive scientific literature syntheses.

---

## 🎯 Project Objectives

The main objective of ResearchMate is to simplify the process of scientific literature analysis by providing an intelligent platform that can:

- Extract and process information from scientific PDF documents.
- Generate structured summaries of scientific papers.
- Identify research problems, objectives, methodologies, contributions, and results.
- Answer questions based on the content of uploaded scientific papers.
- Compare multiple scientific papers and highlight their similarities and differences.
- Generate comprehensive scientific literature syntheses.
- Provide source references to help users identify the origin of information.

## ✨ Main Features

### 1. Multiple PDF Upload
- Upload multiple scientific PDF documents.
- Extract text from each document.
- Display document information, including page and chunk counts.

### 2. Scientific Paper Summarization
Generate structured summaries containing:
- Research Problem
- Objectives
- Methodology
- Main Contributions
- Results and Conclusions
- Limitations

### 3. Intelligent Question Answering (RAG)
- Ask questions about uploaded scientific papers.
- Retrieve relevant text chunks using a TF-IDF-based retrieval approach and cosine similarity.
- Generate contextual answers using the Gemini LLM.
- Display source information, including paper names and page references.

### 4. Research Paper Comparison
Compare at least two scientific papers based on:
- Research problems and objectives.
- Methodological approaches.
- Main contributions.
- Experimental results.
- Similarities and differences.
- Limitations.

### 5. Scientific Literature Synthesis
Generate a comprehensive synthesis combining information from multiple scientific papers, including:
- Research context.
- Research problems and objectives.
- Methodological approaches.
- Main findings and contributions.
- Similarities and differences.
- Research gaps and limitations.
- Overall scientific synthesis.
- Future perspectives.

### 6. Downloadable Results
Download the generated scientific literature synthesis in Markdown format.

---

## 🏗️ System Architecture

ResearchMate follows a simplified Retrieval-Augmented Generation (RAG) architecture.

The system is composed of the following stages:

1. **PDF Upload:** Users upload one or more scientific papers.
2. **Text Extraction:** PyMuPDF extracts text page by page.
3. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Text Representation:** A custom TF-IDF-like approach creates numerical representations of text chunks.
5. **Information Retrieval:** Cosine similarity identifies the most relevant chunks according to the user's question.
6. **Context Construction:** Retrieved chunks are combined with their paper names and page references.
7. **LLM Generation:** Gemini generates answers and scientific analyses using the retrieved context.
8. **Presentation:** Streamlit displays the generated results through an interactive interface.

### Architecture Workflow

```text
        Scientific PDF Papers
                 |
                 v
          PDF Text Extraction
              (PyMuPDF)
                 |
                 v
           Text Chunking
          (Overlap Strategy)
                 |
                 v
       TF-IDF-like Representation
                 |
                 v
         Similarity Retrieval
          (Cosine Similarity)
                 |
                 v
         Relevant Text Chunks
                 |
                 v
        Context Construction
                 |
                 v
          Gemini LLM API
                 |
                 v
       Generated Research Results
                 |
                 v
          Streamlit Interface
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application |
| PyMuPDF | PDF text extraction |
| Google Gemini API | AI-powered text generation and analysis |
| TF-IDF-like Representation | Text representation and retrieval |
| Cosine Similarity | Finding relevant text chunks |
| Python-dotenv | Environment variable management |

### AI Approach

ResearchMate uses a pre-trained Large Language Model through the Gemini API, combined with a retrieval mechanism.

The project does not train an LLM from scratch or perform fine-tuning. Instead, it uses retrieved scientific paper excerpts as context to generate grounded responses.

---

## 📁 Project Structure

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

### Main Modules

- **app.py:** Main Streamlit application and user interface.
- **pdf_processor.py:** Extracts text from PDF documents.
- **text_processor.py:** Splits extracted text into overlapping chunks.
- **embedding_processor.py:** Implements text representation and similarity-based retrieval.
- **llm_processor.py:** Handles question answering using the Gemini API.
- **summary_processor.py:** Implements paper summarization, comparison, and literature synthesis.

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ResearchMate
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install streamlit pymupdf python-dotenv google-genai
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own Gemini API key.

**Important:** Never publish your API key or commit your `.env` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

🎥 Project Demonstration

Watch the demonstration video to explore ResearchMate's main features, including scientific paper summarization, intelligent question answering, paper comparison, and literature synthesis.

[▶ Watch ResearchMate Demo](https://drive.google.com/file/d/17mFQO4dXSUloTK8kyprsC-Z4r8QRoHnc/view?usp=sharing)
---

##  Future Improvements

Potential improvements include:

- Integration of semantic embeddings for improved retrieval.
- Integration of a vector database such as ChromaDB.
- More advanced document citation and reference validation.
- Exporting reports to PDF and DOCX.
- Support for additional document formats.
- Improved multilingual scientific analysis.

---

##  Project Information

**Project Name:** ResearchMate – AI Scientific Research Assistant

**Project Type:** Individual Academic Project

**Course:** Advanced Artificial Intelligence

**Institution:** École Nationale des Sciences et Technologies Avancées de Borj Cédria (ENSTAB)

**Academic Year:** 2026–2027

**Supervisor:** Amira Echtioui

