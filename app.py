
import streamlit as st
from itertools import product
from math import comb, factorial
from io import StringIO
import csv


# ============================================================
# 1. CONFIGURATION DE LA PAGE
# ============================================================

st.set_page_config(
    page_title="DNA Sequence Generator",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. STYLE GRAPHIQUE
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
    border-right: 1px solid #263650;
}

h1, h2, h3 {
    color: #E2E8F0;
}

p, label, .stMarkdown {
    color: #CBD5E1;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #67E8F9;
    margin-bottom: 5px;
}

.subtitle {
    color: #94A3B8;
    font-size: 17px;
    margin-bottom: 25px;
}

.info-card {
    background: linear-gradient(135deg, #172A46, #172554);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #29466B;
    margin-bottom: 15px;
}

.metric-card {
    background-color: #172A46;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #29466B;
    text-align: center;
}

.metric-label {
    color: #94A3B8;
    font-size: 14px;
}

.metric-value {
    color: #67E8F9;
    font-size: 27px;
    font-weight: bold;
}

.sequence {
    background-color: #172A46;
    color: #67E8F9;
    padding: 10px 15px;
    border-radius: 8px;
    margin: 5px;
    display: inline-block;
    font-family: monospace;
    font-size: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #0891B2, #6366F1);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 25px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #0E7490, #4F46E5);
    color: white;
}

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

    # Génération des mots sur l'alphabet ADN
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

    # Ensemble F : composition imposée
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

    st.caption("Combinatorics Mini-Project")

    st.markdown("---")

    choice = st.selectbox(
        "Choose a DNA sequence set",
        options=list(SETS.keys()),
        format_func=lambda x: f"{x} — {SETS[x]['title']}"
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
# 8. TITRE PRINCIPAL
# ============================================================

st.markdown(
    '<div class="main-title">🧬 DNA Sequence Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Explore DNA sequences through combinatorics</div>',
    unsafe_allow_html=True
)


# ============================================================
# 9. PRESENTATION DE L'ENSEMBLE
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
# 10. CALCUL MATHEMATIQUE
# ============================================================

mathematical_count = calculate_count(choice, int(n), k)


# ============================================================
# 11. AFFICHAGE DES FORMULES
# ============================================================

st.markdown("### 📐 Mathematical formula")

st.latex(selected_set["formula"])

if choice == "D":
    st.caption("Initial conditions: d₀ = 1 and d₁ = 4.")

elif choice == "E":
    st.caption("Initial conditions: e₀ = 1, e₁ = 4 and e₂ = 16.")


# ============================================================
# 12. PARAMETRES ET RESULTATS
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Sequence length", n)

with col2:
    st.metric("Alphabet size", 4)

with col3:
    st.metric("Mathematical count", f"{mathematical_count:,}")


# ============================================================
# 13. GENERATION ET COMPTAGE
# ============================================================

st.markdown("---")

st.markdown("### 🚀 Generate DNA sequences")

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
            f"Reduce n to {n - 1} or choose another set."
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

        # Résultats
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

        # Vérification
        if mathematical_count == generated_count:

            st.success(
                "Mathematical result = Generated list count"
            )

        else:

            st.error(
                "The two counts are different. Please verify the algorithm."
            )

        # Affichage des premières séquences
        st.markdown("### 🔬 Generated sequences")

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

                    column.code(preview[index])

        # Téléchargement CSV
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
# 14. INFORMATIONS DU PROJET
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

st.markdown(
    "<center><small>DNA Sequence Generator · Python & Streamlit</small></center>",
    unsafe_allow_html=True
)

