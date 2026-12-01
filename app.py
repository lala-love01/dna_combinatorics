
import streamlit as st
from itertools import product
from math import comb, factorial
from io import StringIO
import csv
import base64
from pathlib import Path

image_path = Path(__file__).resolve().parent / "assets" / "dna_sidebar.jpg"
with image_path.open("rb") as image_file:
    dna_header_image = base64.b64encode(image_file.read()).decode("ascii")

# ============================================================
# 1. CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="DNA Sequence Generator",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. DESIGN GRAPHIQUE
# ============================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at 12% 10%,
            rgba(116, 72, 120, 0.42), transparent 38%),
        radial-gradient(ellipse at 75% 85%,
            rgba(24, 125, 165, 0.20), transparent 38%),
        linear-gradient(115deg, #18213D 0%, #102644 48%, #071B35 100%);
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17233F, #0B203B);
    border-right: 1px solid rgba(135, 190, 225, 0.25);
}

[data-testid="stSidebar"] * {
    color: #F8F5FA !important;
}

h1, h2, h3 {
    color: #FFFFFF;
}

p, label, .stMarkdown {
    color: #E5EAF4;
}

.info-card {
    background: linear-gradient(
        120deg,
        rgba(65, 66, 105, 0.80),
        rgba(15, 49, 79, 0.92)
    );
    padding: 22px;
    border-radius: 17px;
    border: 1px solid rgba(112, 199, 230, 0.35);
    margin-bottom: 18px;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.16);
}

.metric-card {
    background: linear-gradient(145deg, #253653, #142B49);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(135, 190, 225, 0.30);
    text-align: center;
}

.metric-label {
    color: #C0D4E7;
    font-size: 14px;
}

.metric-value {
    color: #F28BA8;
    font-size: 27px;
    font-weight: bold;
}

.sequence {
    background: linear-gradient(120deg, #203B5D, #16324F);
    color: #69E2F4;
    padding: 10px 15px;
    border-radius: 8px;
    margin: 5px;
    display: inline-block;
    font-family: monospace;
    font-size: 15px;
    border: 1px solid rgba(105, 226, 244, 0.25);
}

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(90deg, #E9789D, #B47DC2, #32BBD5) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
    width: 100%;
    transition: all 0.3s ease !important;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: linear-gradient(90deg, #F28BA8, #A78BDA, #55D8EB) !important;
    color: #FFFFFF !important;
    transform: translateY(-2px);
}

div[data-testid="stNumberInput"] button {
    background: linear-gradient(135deg, #E9789D, #B47DC2, #32BBD5) !important;
    border: none !important;
    color: #FFFFFF !important;
}

div[data-testid="stNumberInput"] button svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

.stNumberInput input {
    background-color: #203653;
    color: white;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: linear-gradient(90deg, #E9789D, #B47DC2, #32BBD5) !important;
    border: none !important;
    border-radius: 11px !important;
    color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #0B203B !important;
    -webkit-text-fill-color: #0B203B !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #172B49 !important;
}

[role="option"] {
    background: #172B49 !important;
    color: #FFFFFF !important;
}

[role="option"]:hover {
    background: #B47DC2 !important;
    color: #FFFFFF !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #253653, #142B49);
    border: 1px solid rgba(135, 190, 225, 0.30);
    padding: 15px;
    border-radius: 14px;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 0.5rem !important;
    padding-bottom: 0.5rem !important;
}

[data-testid="stVerticalBlock"] {
    gap: 0.7rem !important;
}

.info-card {
    padding: 14px 22px !important;
    margin-top: 0 !important;
    margin-bottom: 8px !important;
}

.info-card h2 {
    margin-top: 5px !important;
    margin-bottom: 8px !important;
    font-size: 27px !important;
}

.info-card p {
    margin-bottom: 5px !important;
}

h3 {
    margin-top: 8px !important;
    margin-bottom: 5px !important;
}

div[data-testid="stMetric"] {
    padding: 10px 15px !important;
}

hr {
    border-color: rgba(160, 194, 225, 0.25);
    margin-top: 10px !important;
    margin-bottom: 10px !important;
}

h2, h3 {
    padding-top: 0 !important;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<style>
header[data-testid="stHeader"] {{
    background: #FFFFFF !important;
    height: 88px !important;
    position: relative;
}}

header[data-testid="stHeader"]::before {{
    content: "";
    position: absolute;
    left: 30px;
    top: 10px;
    width: 68px;
    height: 68px;
    background-image: url("data:image/jpeg;base64,{dna_header_image}");
    background-size: cover;
    background-position: center;
    border-radius: 10px;
}}

header[data-testid="stHeader"]::after {{
    content: "DNA SEQUENCE GENERATOR";
    position: absolute;
    left: 115px;
    top: 24px;
    color: #18213D;
    font-size: 27px;
    font-weight: 900;
    letter-spacing: 1.5px;
}}

@media (max-width: 600px) {{
    header[data-testid="stHeader"]::before {{
        left: 12px;
        width: 52px;
        height: 52px;
        top: 18px;
    }}

    header[data-testid="stHeader"]::after {{
        left: 74px;
        top: 31px;
        font-size: 17px;
        letter-spacing: 0.5px;
    }}
}}
</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. CONSTANTES
# ============================================================

DNA = ["A", "C", "G", "T"]

MAX_COUNT = 200_000
MAX_DOWNLOAD = 100_000
PREVIEW_LIMIT = 100


# ============================================================
# 4. FORMULES MATHEMATIQUES
# ============================================================

def calculate_count(choice, n, k=None):

    if choice == "A":
        return 4 ** n

    elif choice == "B":
        return 3 ** n

    elif choice == "C":
        return (4 ** n - 2 ** n) // 2

    elif choice == "D":

        if n == 0:
            return 1

        if n == 1:
            return 4

        previous_previous = 1
        previous = 4

        for i in range(2, n + 1):
            current = 3 * previous + 3 * previous_previous
            previous_previous = previous
            previous = current

        return previous

    elif choice == "E":

        values = [1, 4, 16]

        if n <= 2:
            return values[n]

        for i in range(3, n + 1):
            current = 4 * values[i - 1] - values[i - 3]
            values.append(current)

        return values[n]

    elif choice == "F":

        return factorial(10) // (
            factorial(2) *
            factorial(4) *
            factorial(3) *
            factorial(1)
        )

    elif choice == "G":

        if k is None or k < 0 or k > n:
            return 0

        return comb(n, k) * (2 ** n)


# ============================================================
# 5. GENERATION DES SEQUENCES
# ============================================================

def generate_sequences(choice, n, k=None):

    if choice in ["A", "B", "C", "D", "E", "G"]:

        for letters in product(DNA, repeat=n):

            sequence = "".join(letters)

            if choice == "A":
                yield sequence

            elif choice == "B":
                if "A" not in sequence:
                    yield sequence

            elif choice == "C":
                if sequence.count("A") % 2 == 1:
                    yield sequence

            elif choice == "D":
                if "TT" not in sequence:
                    yield sequence

            elif choice == "E":
                if "TAG" not in sequence:
                    yield sequence

            elif choice == "G":
                gc_count = sequence.count("C") + sequence.count("G")

                if gc_count == k:
                    yield sequence

    elif choice == "F":

        for letters in product(DNA, repeat=10):

            sequence = "".join(letters)

            if (
                sequence.count("A") == 2
                and sequence.count("C") == 4
                and sequence.count("G") == 3
                and sequence.count("T") == 1
            ):
                yield sequence


# ============================================================
# 6. DESCRIPTION DES ENSEMBLES
# ============================================================

SETS = {

    "A": {
        "title": "All DNA sequences",
        "description": "All sequences of length n without any restriction.",
        "formula": r"4^n"
    },

    "B": {
        "title": "Sequences without A",
        "description": "Sequences of length n that do not contain the letter A.",
        "formula": r"3^n"
    },

    "C": {
        "title": "Odd number of A",
        "description": "Sequences containing an odd number of letters A.",
        "formula": r"\frac{4^n-2^n}{2}"
    },

    "D": {
        "title": "No consecutive T",
        "description": "Sequences that do not contain two consecutive letters T.",
        "formula": r"d_n=3d_{n-1}+3d_{n-2}"
    },

    "E": {
        "title": "No TAG motif",
        "description": "Sequences that do not contain TAG as a contiguous substring.",
        "formula": r"e_n=4e_{n-1}-e_{n-3}"
    },

    "F": {
        "title": "Fixed DNA composition",
        "description": "Length 10: exactly 2 A, 4 C, 3 G and 1 T.",
        "formula": r"\frac{10!}{2!4!3!1!}"
    },

    "G": {
        "title": "Exactly k bases in C or G",
        "description": "Sequences containing exactly k bases belonging to {C, G}.",
        "formula": r"\binom{n}{k}2^n"
    }

}


# ============================================================
# 7. BARRE LATERALE
# ============================================================

with st.sidebar:

    st.markdown("## 🧬 DNA LAB")
    st.caption("COMBINATORICS MINI-PROJECT")
    st.caption("ALCIMA & Gracia GOKAR")
    st.caption("M1 HEALTH - IA")

    st.markdown("---")

    choice = st.selectbox(
        "Choose a DNA sequence set",
        options=list(SETS.keys()),
        format_func=lambda x: f"{x} - {SETS[x]['title']}"
    )

    st.markdown("---")

    st.markdown("### ⚙️ Parameters")

    if choice == "F":

        n = 10
        k = None

        st.info("The sequence length is fixed at 10.")

    else:

        n = st.number_input(
            "Sequence length (n)",
            min_value=0,
            max_value=10,
            value=3,
            step=1
        )

        k = None

        if choice == "G":

            k = st.number_input(
                "Number of C or G bases (k)",
                min_value=0,
                max_value=int(n),
                value=min(2, int(n)),
                step=1
            )

    st.markdown("---")

    st.caption("DNA alphabet: A · C · G · T")
    st.caption("Developed with Python and Streamlit")


# ============================================================
# 8. TITRE PRINCIPAL (AFFICHE DANS L'ENTETE)
# ============================================================

# ============================================================
# 9. MAIN - PRESENTATION DE L'ENSEMBLE
# ============================================================

selected_set = SETS[choice]

st.markdown(
    f"""
    <div class="info-card">
        <h2>{choice}. {selected_set["title"]}</h2>
        <p>{selected_set["description"]}</p>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 10. MAIN - CALCUL MATHEMATIQUE
# ============================================================

mathematical_count = calculate_count(choice, int(n), k)


# ============================================================
# 11. MAIN - FORMULES MATHEMATIQUES
# ============================================================

st.markdown("### 📐 Mathematical formula")

st.latex(selected_set["formula"])

if choice == "D":
    st.caption("Initial conditions: d₀ = 1 and d₁ = 4.")

elif choice == "E":
    st.caption("Initial conditions: e₀ = 1, e₁ = 4 and e₂ = 16.")


# ============================================================
# 12. MAIN - PARAMETRES ET STATISTIQUES
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Sequence length", n)

with col2:
    st.metric("Alphabet size", 4)

with col3:
    st.metric("Mathematical count", f"{mathematical_count:,}")


# ============================================================
# 13. MAIN - GENERATION ET COMPTAGE
# ============================================================

st.markdown("---")

st.markdown("Generate DNA sequences")

st.write(
    "Click the button below to generate the sequences "
    "that satisfy the selected constraints."
)

if st.button("🧬 Generate sequences"):

    if mathematical_count > MAX_COUNT:

        st.warning(
            f"The theoretical number of sequences is "
            f"{mathematical_count:,}. This is too large for "
            f"the application's verification counter. "
            f"Please reduce n or choose another set."
        )

    else:

        with st.spinner("Generating sequences..."):

            sequences = list(
                generate_sequences(choice, int(n), k)
            )

        generated_count = len(sequences)

        st.session_state["sequences"] = sequences
        st.session_state["generated_count"] = generated_count
        st.session_state["selected_choice"] = choice

        st.success("Generation completed successfully!")

        # RESULTATS

        result1, result2 = st.columns(2)

        with result1:
            st.metric(
                "Mathematical count",
                f"{mathematical_count:,}"
            )

        with result2:
            st.metric(
                "Generated list count",
                f"{generated_count:,}"
            )

        # VERIFICATION

        if mathematical_count == generated_count:

            st.success(
                "✅ Mathematical result = Generated list count"
            )

        else:

            st.error(
                "❌ The two counts are different. Please verify the algorithm."
            )

        # AFFICHAGE DES SEQUENCES

        st.markdown(" Generated sequences")

        st.caption(
            f"Showing the first {min(PREVIEW_LIMIT, generated_count)} "
            f"sequences out of {generated_count:,}."
        )

        preview = sequences[:PREVIEW_LIMIT]

        for i in range(0, len(preview), 5):

            row = st.columns(5)

            for j, column in enumerate(row):

                index = i + j

                if index < len(preview):

                    column.markdown(
                        f'<div class="sequence">{preview[index]}</div>',
                        unsafe_allow_html=True
                    )

        # TELECHARGEMENT CSV

        if generated_count <= MAX_DOWNLOAD:

            output = StringIO()
            writer = csv.writer(output)

            writer.writerow(["DNA Sequence"])

            for sequence in sequences:
                writer.writerow([sequence])

            st.download_button(
                label="⬇️ Download all sequences (CSV)",
                data=output.getvalue(),
                file_name=f"DNA_sequences_set_{choice}.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "CSV download is disabled for this result because "
                "the number of sequences exceeds the download limit."
            )


# ============================================================
# 14. MAIN - INFORMATIONS DU PROJET
# ============================================================

st.markdown("---")

with st.expander("ℹ️ About this project"):

    st.write("""
    This application is part of a Combinatorics Mini-Project.

    Its objective is to generate DNA sequences under different
    mathematical constraints and compare theoretical counts
    with the number of generated sequences.

    DNA alphabet:

    A = Adenine

    C = Cytosine

    G = Guanine

    T = Thymine
    """)


# ============================================================
# 15. MAIN - PIED DE PAGE
# ============================================================

st.markdown(
    """
    <div style="
        text-align:center;
        padding:25px 10px;
        color:#B9D9EF;
        font-size:13px;
    ">
        🧬 DNA SEQUENCE GENERATOR
        <br>
        <span style="color:#F28BA8;">
            COMBINATORICS MINI-PROJECT
        </span>
        <br><br>
        Dieula ALCIMA & Gracia GOKAR
        <br>
        M1 HEALTH - IA
    </div>
    """,
    unsafe_allow_html=True
)
