import streamlit as st
import base64


from src.summary_processor import (
    summarize_paper,
    compare_papers,
    generate_synthesis
)
from src.llm_processor import generate_answer
from src.pdf_processor import extract_text_from_pdf
from src.text_processor import split_text_into_chunks
from src.embedding_processor import (
    create_embeddings,
    search_similar_chunks
)


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="ResearchMate | Scientific Assistant",
    page_icon="📚",
    layout="wide"
)


# ----------------------------------
# LOAD IMAGES
# ----------------------------------

def get_base64_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()


background = get_base64_image("assets/background.jpg")
snoopy_right = get_base64_image("assets/snoopy.png")
snoopy_left = get_base64_image("assets/snoopy1.webp")


# ----------------------------------
# CUSTOM DESIGN
# ----------------------------------


st.markdown(f"""
<style>

/* Background image (covers the whole page, dark fallback colour) */
.stApp {{
    background-color: #2B1B10;
    background-image: url("data:image/jpeg;base64,{background}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;
    color: #FFF8EE;
}}

/* Make Streamlit's own containers transparent so the background shows */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"],
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {{
    background: transparent !important;
}}

/* Main content: compact, with a soft warm-brown panel for contrast */
.block-container,
[data-testid="stMainBlockContainer"] {{
    max-width: 1150px;
    padding-top: 1.5rem !important;
    padding-bottom: 1.2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    background: rgba(40, 27, 17, 0.72);
    border-radius: 20px;
}}

/* Tighter vertical rhythm */
[data-testid="stVerticalBlock"] {{
    gap: 0.7rem;
}}

hr {{
    margin: 0.8rem 0 !important;
    border-color: rgba(255, 248, 238, 0.30) !important;
}}

/* Titles */
h1, h2, h3 {{
    color: #FFF8EE !important;
    font-family: Georgia, serif !important;
    padding-top: 0.2rem !important;
    padding-bottom: 0.2rem !important;
}}

/* Regular text */
.block-container p,
.block-container li,
.block-container label,
.block-container [data-testid="stMarkdownContainer"],
.block-container [data-testid="stWidgetLabel"] * {{
    color: #FFF8EE;
}}

[data-testid="stCaptionContainer"] * {{
    color: #EADCC8 !important;
}}

[data-testid="stSpinner"] * {{
    color: #FFF8EE !important;
}}

/* Hero and section labels */
.hero {{
    margin-bottom: 0.3rem;
}}

.hero h1 {{
    color: #FFFFFF !important;
    margin: 0;
    padding: 0;
}}

.hero p {{
    color: #FFF8EE !important;
    margin-bottom: 0.4rem;
}}

.section-label {{
    color: #F3E3C8 !important;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 0.1rem;
}}

/* Bordered containers: keep a visible cream border */
[data-testid="stVerticalBlockBorderWrapper"] {{
    border-color: rgba(230, 216, 200, 0.55) !important;
}}

/* Research Library */
.library-card {{
    background: rgba(255, 250, 240, 0.97);
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #E6D8C8;
}}

.upload-section {{
    background-color: #F8F3EB;
    border: 1px solid #CDBBA7;
    border-radius: 18px;
    padding: 24px;
}}

/* Upload area */
[data-testid="stFileUploader"] {{
    background: rgba(255, 250, 240, 0.97);
    border: 2px dashed #C9AC8D;
    border-radius: 15px;
    padding: 14px;
}}

[data-testid="stFileUploader"] section,
[data-testid="stFileUploaderFile"],
[data-testid="stFileUploaderDropzone"] {{
    background: transparent !important;
}}

[data-testid="stFileUploader"] * {{
    color: #3E2C20 !important;
}}

/* Metrics */
[data-testid="stMetric"] {{
    background: rgba(255, 250, 240, 0.97);
    border: 1px solid #E6D8C8;
    padding: 14px 18px;
    border-radius: 15px;
}}

[data-testid="stMetric"] * {{
    color: #3E2C20 !important;
}}

/* Alerts (info / success / warning / error) */
[data-testid="stAlert"],
[data-testid="stAlert"] > div {{
    background: #FFF8EE !important;
    border-radius: 12px;
}}

[data-testid="stAlert"] * {{
    color: #3E2C20 !important;
}}

/* Buttons */
.block-container button {{
    background: #F8F3EB !important;
    border: 1px solid #C9AC8D !important;
    color: #3E2C20 !important;
}}

.block-container button * {{
    color: #3E2C20 !important;
}}

.block-container button:hover {{
    background: #EBDDC8 !important;
    border-color: #8B6B4E !important;
}}

/* Text input */
[data-baseweb="input"],
[data-baseweb="base-input"],
[data-baseweb="input"] input {{
    background: #FFFAF0 !important;
    color: #3E2C20 !important;
    -webkit-text-fill-color: #3E2C20 !important;
}}

[data-baseweb="input"] {{
    border: 1px solid #C9AC8D !important;
    border-radius: 10px;
}}

input::placeholder,
textarea::placeholder {{
    color: #7A6350 !important;
    -webkit-text-fill-color: #7A6350 !important;
    opacity: 1 !important;
}}

/* Select / multiselect */
[data-baseweb="select"] > div {{
    background: #FFFAF0 !important;
    border: 1px solid #C9AC8D !important;
    border-radius: 10px;
}}

[data-baseweb="select"] * {{
    color: #3E2C20 !important;
}}

[data-baseweb="select"] svg {{
    fill: #3E2C20 !important;
}}

[data-baseweb="tag"] {{
    background: #7A5A41 !important;
}}

[data-baseweb="tag"],
[data-baseweb="tag"] * {{
    color: #FFF8EE !important;
}}

/* Dropdown lists (rendered outside the main container) */
[data-baseweb="popover"] ul,
[data-baseweb="popover"] li,
[data-baseweb="popover"] [role="option"] {{
    background: #FFFAF0 !important;
    color: #3E2C20 !important;
}}

[data-baseweb="popover"] li:hover,
[data-baseweb="popover"] [role="option"]:hover {{
    background: #EBDDC8 !important;
}}

/* Expander */
[data-testid="stExpander"] details {{
    background: rgba(255, 250, 240, 0.97);
    border: 1px solid #E6D8C8;
    border-radius: 12px;
}}

[data-testid="stExpander"] * {{
    color: #3E2C20 !important;
}}

/* Empty-state card (cream background needs dark text) */
.block-container div[style*="FFFCF7"] h3 {{
    color: #49352A !important;
}}

.block-container div[style*="FFFCF7"] p {{
    color: #5A4636 !important;
}}

/* Footer */
.footer {{
    text-align: center;
    color: #FFF8EE;
    padding: 0.4rem 0 0 0;
    margin: 0;
    font-size: 0.9rem;
}}

/* Snoopy decorations */
.snoopy-right {{
    position: fixed;
    bottom: 15px;
    right: 15px;
    width: 130px;
    z-index: 999;
    cursor: pointer;
}}

.snoopy-left {{
    position: fixed;
    bottom: 15px;
    left: 15px;
    width: 130px;
    z-index: 999;
    pointer-events: none;
}}

</style>

<img class="snoopy-right" src="data:image/png;base64,{snoopy_right}">
<img class="snoopy-left" src="data:image/webp;base64,{snoopy_left}">

""", unsafe_allow_html=True)


# SESSION STATE
# ----------------------------------

default_values = {
    "papers": {},
    "comparison": None,
    "pages": None,
    "chunks": None,
    "vocabulary": None,
    "embeddings": None,
    "processed_file": None,
    "active_file_signature": None,
    "summary": None,
    "last_answer": None,
    "last_sources": None,
    "synthesis": None,
}

for key, value in default_values.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ----------------------------------
# HERO SECTION
# ----------------------------------

st.markdown("""
<div class="hero">
    <h1>📚 ResearchMate</h1>
    <p>
        Your intelligent companion for scientific research.
        Explore papers, discover insights and understand research
        with the power of AI.
    </p>
</div>
""", unsafe_allow_html=True)


# ----------------------------------
# PDF UPLOAD
# ----------------------------------

st.markdown(
    '<div class="section-label">YOUR RESEARCH LIBRARY</div>',
    unsafe_allow_html=True
)

st.subheader("Upload a Scientific Paper")

st.write(
    "Choose a PDF article to start exploring its content."
)


uploaded_files = st.file_uploader(
    "Select your scientific papers",
    type=["pdf"],
    accept_multiple_files=True,
    label_visibility="collapsed"
)

if uploaded_files:

    file_signature = tuple(
        (pdf.name, pdf.size)
        for pdf in uploaded_files
    )

    if file_signature != st.session_state.active_file_signature:

        st.session_state.pages = None
        st.session_state.chunks = None
        st.session_state.vocabulary = None
        st.session_state.embeddings = None
        st.session_state.processed_file = None
        st.session_state.papers = {}
        st.session_state.summary = None
        st.session_state.last_answer = None
        st.session_state.last_sources = None

        st.session_state.active_file_signature = file_signature

    st.info(f"Selected papers: {len(uploaded_files)}")

    for pdf in uploaded_files:
        st.write(f"📄 {pdf.name}")

    if st.button("✨ Process My Papers", use_container_width=True):

        processed_papers = {}

        with st.spinner("Preparing your scientific papers..."):

            try:
                for index, pdf in enumerate(uploaded_files, start=1):

                    pages = extract_text_from_pdf(pdf)
                    chunks = split_text_into_chunks(pages)

                    if not chunks:
                        st.warning(
                            f"No text could be extracted from {pdf.name}"
                        )
                        continue

                    vocabulary, embeddings = create_embeddings(chunks)

                    paper_key = f"{index}_{pdf.name}"

                    processed_papers[paper_key] = {
                        "name": pdf.name,
                        "pages": pages,
                        "chunks": chunks,
                        "vocabulary": vocabulary,
                        "embeddings": embeddings
                    }

                if processed_papers:

                    st.session_state.papers = processed_papers

                    # Keep the first paper as the active paper
                    first_paper = next(
                        iter(processed_papers.values())
                    )

                    st.session_state.pages = first_paper["pages"]
                    st.session_state.chunks = first_paper["chunks"]
                    st.session_state.vocabulary = first_paper["vocabulary"]
                    st.session_state.embeddings = first_paper["embeddings"]
                    st.session_state.processed_file = first_paper["name"]

                    st.session_state.summary = None
                    st.session_state.last_answer = None
                    st.session_state.last_sources = None

                    st.success(
                        f"Successfully processed {len(processed_papers)} paper(s)!"
                    )

                else:
                    st.error("No papers could be processed.")

            except Exception as error:
                st.error(f"Processing error: {error}")



# ----------------------------------
# DOCUMENT WORKSPACE
# ----------------------------------


if st.session_state.pages is not None:

    st.divider()

    st.markdown(
        '<div class="section-label">DOCUMENT OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your Research Workspace")

    st.markdown("**Your Processed Papers**")

    for paper in st.session_state.papers.values():
        st.write(
            f"📄 **{paper['name']}** — "
            f"{len(paper['pages'])} pages · "
            f"{len(paper['chunks'])} text segments"
        )

    total_pages = sum(
        len(paper["pages"])
        for paper in st.session_state.papers.values()
    )

    total_chunks = sum(
        len(paper["chunks"])
        for paper in st.session_state.papers.values()
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Papers", len(st.session_state.papers))

    with col2:
        st.metric("Total Pages", total_pages)

    with col3:
        st.metric("Text Segments Processed", total_chunks)

    # ----------------------------------
    # PAPER SUMMARY
    # ----------------------------------

    st.divider()

    st.markdown(
        '<div class="section-label">AI RESEARCH ANALYSIS</div>',
        unsafe_allow_html=True
    )

    st.subheader("📄 Scientific Paper Summary")

    st.write(
        "Discover the main ideas, methodology and contributions "
        "of your research paper."
    )

    if st.button("Generate Paper Summary"):

        with st.spinner("Analyzing your scientific paper..."):

            try:
                summary = summarize_paper(
                    st.session_state.pages
                )

                st.session_state.summary = summary

            except Exception as error:
                st.error(f"Summary error: {error}")

    if st.session_state.summary:

        with st.container(border=True):
            st.markdown(st.session_state.summary)



# ----------------------------------
# RESEARCH PAPER COMPARISON
# ----------------------------------

st.divider()

st.markdown(
    '<div class="section-label">COMPARATIVE RESEARCH ANALYSIS</div>',
    unsafe_allow_html=True
)

st.subheader("🔬 Compare Scientific Papers")

st.write(
    "Select at least two scientific papers to compare "
    "their objectives, methodologies, contributions and results."
)

paper_names = [
    paper["name"]
    for paper in st.session_state.papers.values()
]

selected_names = st.multiselect(
    "Choose papers to compare",
    options=paper_names,
    placeholder="Select at least two papers..."
)

if st.button("✨ Compare Selected Papers", use_container_width=True):

    if len(selected_names) < 2:
        st.warning("Please select at least two papers.")

    else:
        selected_papers = [
            paper
            for paper in st.session_state.papers.values()
            if paper["name"] in selected_names
        ]

        with st.spinner("ResearchMate is comparing your papers..."):

            try:
                comparison = compare_papers(selected_papers)

                st.session_state.comparison = comparison

            except Exception as error:
                st.error(f"Comparison error: {error}")

if st.session_state.comparison:

    with st.container(border=True):

        st.markdown("### 📊 Comparative Analysis")

        st.markdown(st.session_state.comparison)


# ----------------------------------
# SCIENTIFIC LITERATURE SYNTHESIS
# ----------------------------------

st.divider()

st.markdown(
    '<div class="section-label">SCIENTIFIC KNOWLEDGE SYNTHESIS</div>',
    unsafe_allow_html=True
)

st.subheader("📚 Generate Scientific Synthesis")

st.write(
    "Generate a comprehensive literature synthesis "
    "by combining insights from multiple scientific papers."
)

synthesis_names = st.multiselect(
    "Choose papers for your synthesis",
    options=paper_names,
    placeholder="Select at least two papers...",
    key="synthesis_paper_selection"
)

if st.button(
    "✨ Generate Scientific Synthesis",
    use_container_width=True
):

    if len(synthesis_names) < 2:
        st.warning("Please select at least two papers.")

    else:

        selected_synthesis_papers = [
            paper
            for paper in st.session_state.papers.values()
            if paper["name"] in synthesis_names
        ]

        with st.spinner(
            "ResearchMate is generating your scientific synthesis..."
        ):

            try:
                synthesis = generate_synthesis(
                    selected_synthesis_papers
                )

                st.session_state.synthesis = synthesis

            except Exception as error:
                st.error(f"Synthesis error: {error}")

if st.session_state.get("synthesis"):

    with st.container(border=True):

        st.markdown("### 📖 Scientific Literature Synthesis")

        st.markdown(st.session_state.synthesis)

        st.download_button(
            label="📥 Download Synthesis",
            data=st.session_state.synthesis,
            file_name="ResearchMate_Scientific_Synthesis.md",
            mime="text/markdown",
            use_container_width=True
        )


    # ----------------------------------
   
    # ----------------------------------
    # QUESTION ANSWERING
    # ----------------------------------

    st.divider()

    st.markdown(
        '<div class="section-label">INTERACTIVE RESEARCH</div>',
        unsafe_allow_html=True
    )

    st.subheader("💬 Ask ResearchMate")

    st.write(
        "Ask questions about one paper or explore "
        "all your uploaded papers together."
    )

    # Paper selection
    paper_keys = list(st.session_state.papers.keys())

    selected_paper = st.selectbox(
        "Search in",
        options=["All Papers"] + paper_keys,
        format_func=lambda key: (
            "All Papers"
            if key == "All Papers"
            else st.session_state.papers[key]["name"]
        )
    )

    with st.form("question_form"):

        question = st.text_input(
            "Your question",
            placeholder="e.g. What are the main findings?"
        )

        submitted = st.form_submit_button(
            "Ask ResearchMate"
        )

    if submitted:

        if question.strip():

            with st.spinner("ResearchMate is thinking..."):

                try:
                    all_results = []

                    # Select papers to search
                    if selected_paper == "All Papers":
                        selected_keys = paper_keys
                    else:
                        selected_keys = [selected_paper]

                    # Search each selected paper
                    for paper_key in selected_keys:

                        paper = st.session_state.papers[paper_key]

                        results = search_similar_chunks(
                            question,
                            paper["chunks"],
                            paper["vocabulary"],
                            paper["embeddings"],
                            top_k=3
                        )

                        # Attach paper name to every result
                        for result in results:
                            result["paper_name"] = paper["name"]
                            all_results.append(result)

                    # Keep the most relevant results
                    all_results.sort(
                        key=lambda item: item["score"],
                        reverse=True
                    )

                    all_results = all_results[:5]

                    # Generate answer
                    answer = generate_answer(
                        question,
                        all_results
                    )

                    st.session_state.last_answer = answer

                    st.session_state.last_sources = [
                        {
                            "paper_name": result["paper_name"],
                            "page": result["chunk"]["page"],
                            "score": result["score"]
                        }
                        for result in all_results
                    ]

                except Exception as error:
                    st.error(
                        f"Question answering error: {error}"
                    )

        else:
            st.warning("Please enter a question.")

    # Display answer
    if st.session_state.last_answer:

        with st.container(border=True):

            st.markdown("### ✨ ResearchMate's Answer")

            st.markdown(st.session_state.last_answer)

            with st.expander("View source pages"):

                for source in st.session_state.last_sources:

                    st.write(
                        f"📄 {source['paper_name']} "
                        f"· Page {source['page']} "
                        f"· Similarity: {source['score']:.3f}"
                    )

# ----------------------------------

else:

    st.divider()

    st.markdown("""
    <div style="
        background: #FFFCF7;
        border: 1px solid #E6D8C8;
        border-radius: 18px;
        padding: 35px;
        text-align: center;
    ">
        <div style="font-size: 42px;">📚</div>
        <h3 style="color: #594333;">Your research journey starts here</h3>
        <p style="color: #806C5B;">
            Upload a scientific paper to summarize its content,
            explore its findings and ask intelligent questions.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("""
<div class="footer">
    ResearchMate · AI-powered Scientific Research Assistant _ Khssib Ichrak
    <br>
    Built to make scientific knowledge easier to explore.
</div>
""", unsafe_allow_html=True)