"""
Uhlelo Lokubala Ukufana Kanye noKwehluka Kwemibhalo YesiZulu


Uhlelo lolu luhlaziya futhi lulinganise ukufana phakathi kwemibhalo emibili
yesiZulu, lusebenzisa izindlela ezahlukene zokubala ukufana kwemibhalo.

Ukusebenzisa:
    streamlit run uhlelo_lokufana_kwemibhalo.py
"""

import re
import difflib

import streamlit as st
import pandas as pd

# Optional heavier dependencies - imported lazily / defensively so the app
# still runs (with reduced functionality) if they are not installed.
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False


# ============================================================
# ISIZULU STOPWORDS (amagama asetshenziswayo kakhulu, angenayo
# ingqikithi enkulu yomqondo wombhalo)
# ============================================================
ISIZULU_STOPWORDS = [
    "the", "and", "a", "of",  # ezinye izilimi ezingase zivele
    "na", "no", "nokho", "kodwa", "futhi", "kanye", "noma", "uma", "lapho",
    "kanti", "njengoba", "ngoba", "kepha", "kanjalo", "kuze", "ukuze",
    "wathi", "wase", "yase", "kwathi", "khona", "lokhu", "lolu", "lezi",
    "lawa", "leli", "loku", "yona", "khona", "nje", "futhi", "kule",
    "kulesi", "kulolu", "kuleli", "kulaba", "kula", "ngathi", "phela",
    "manje", "kade", "kusenjalo", "impela", "yebo", "cha", "we", "wena",
    "mina", "yena", "thina", "nina", "bona", "ngi", "u", "ba", "si", "ni",
    "li", "zi", "ku", "wa", "ya", "e", "i", "o", "la", "nga", "ka", "ma",
]


# ============================================================
# UKUCUBUNGULA UMBHALO (Text preprocessing)
# ============================================================
def hlanza_umbhalo(umbhalo: str, susa_amagama_ajwayelekile: bool = False) -> str:
    """Coca/normalisa umbhalo: konke kuba ngamagama amancane, kususwe
    uphawu olungelona igama, kususwe isikhala esengeziwe."""
    if not umbhalo:
        return ""
    umbhalo = umbhalo.lower()
    umbhalo = re.sub(r"[^\w\sáéíóúàèìòùâêîôûäëïöüñ']", " ", umbhalo, flags=re.UNICODE)
    umbhalo = re.sub(r"\s+", " ", umbhalo).strip()

    if susa_amagama_ajwayelekile:
        amagama = umbhalo.split()
        amagama = [g for g in amagama if g not in ISIZULU_STOPWORDS]
        umbhalo = " ".join(amagama)

    return umbhalo


def bala_amagama(umbhalo: str) -> int:
    return len(umbhalo.split()) if umbhalo else 0


# ============================================================
# IZINDLELA ZOKUBALA UKUFANA (Similarity methods)
# ============================================================
def tfidf_cosine_similarity(umbhalo1: str, umbhalo2: str) -> float:
    """TF-IDF + Cosine Similarity - ibheka ukufana kwesakhiwo/ingqikithi
    yamagama asetshenzisiwe kanye nokubaluleka kwawo."""
    if not SKLEARN_AVAILABLE:
        return 0.0
    if not umbhalo1.strip() or not umbhalo2.strip():
        return 0.0
    try:
        vectorizer = TfidfVectorizer()
        matrix = vectorizer.fit_transform([umbhalo1, umbhalo2])
        score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(score) * 100, 2)
    except ValueError:
        return 0.0


def jaccard_similarity(umbhalo1: str, umbhalo2: str) -> float:
    """Jaccard Similarity - ibheka ukwabelana kwamagama ahlukene
    (unique words) phakathi kwemibhalo emibili."""
    set1 = set(umbhalo1.split())
    set2 = set(umbhalo2.split())
    if not set1 and not set2:
        return 0.0
    intersection = set1.intersection(set2)
    union = set1.union(set2)
    if not union:
        return 0.0
    return round((len(intersection) / len(union)) * 100, 2)


def sequence_matcher_similarity(umbhalo1: str, umbhalo2: str) -> float:
    """Sequence Matcher - ibheka ukufana kohlelo lwezinhlamvu/amagama
    endleleni umbhalo olandelana ngayo."""
    if not umbhalo1.strip() or not umbhalo2.strip():
        return 0.0
    ratio = difflib.SequenceMatcher(None, umbhalo1, umbhalo2).ratio()
    return round(ratio * 100, 2)


def amagama_avamile(umbhalo1: str, umbhalo2: str, inani: int = 15):
    """Buyisela uhlu lwamagama atholakala kuyo yomibili imibhalo."""
    set1 = set(umbhalo1.split())
    set2 = set(umbhalo2.split())
    avamile = sorted(set1.intersection(set2))
    return avamile[:inani], len(avamile)


def chaza_izinga(iphesenti: float) -> str:
    """Nikeza incazelo yesiZulu yezinga lokufana."""
    if iphesenti >= 80:
        return "🟢 Ukufana okuphezulu kakhulu — imibhalo iyafana ngokweqile."
    elif iphesenti >= 60:
        return "🟢 Ukufana okuphezulu — imibhalo ifana kakhulu."
    elif iphesenti >= 40:
        return "🟡 Ukufana okuphakathi — imibhalo ifana ngendlela ethile."
    elif iphesenti >= 20:
        return "🟠 Ukufana okuphansi — imibhalo ifana kancane."
    else:
        return "🔴 Ukufana okuphansi kakhulu — imibhalo ihluke kakhulu."


# ============================================================
# UKUFUNDA IFAYELA (File reading helper)
# ============================================================
def funda_ifayela(ifayela) -> str:
    """Funda okuqukethwe kwisigudlo se-.txt esilayishiwe."""
    if ifayela is None:
        return ""
    try:
        okuqukethwe = ifayela.read()
        if isinstance(okuqukethwe, bytes):
            for ukhodi in ("utf-8", "iso-8859-1", "windows-1252"):
                try:
                    return okuqukethwe.decode(ukhodi)
                except UnicodeDecodeError:
                    continue
            return okuqukethwe.decode("utf-8", errors="ignore")
        return okuqukethwe
    except Exception as iphutha:
        st.error(f"Kwenzeke iphutha ekufundeni kwesigudlo: {iphutha}")
        return ""


# ============================================================
# UKUMISWA KWEKHASI (Page config) - kufanele kube umyalo wokuqala we-st
# ============================================================
st.set_page_config(
    page_title="Uhlelo Lokubala Ukufana Kwemibhalo YesiZulu",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# ISITAYELI ESENGEZIWE (Custom styling)
# ============================================================
st.markdown(
    """
    <style>
    .stTextArea textarea { font-size: 15px; }
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# ---- UI ----
# ============================================================
st.title("🔬 Uhlelo Lokukhiqiza Isibalo Esiveza Ukufana Kwemibhalo™")
st.markdown("### Uhlelo LwesiZulu Lokubala Ukufana Kwemibhalo")
st.markdown("---")

# Sidebar author
with st.sidebar:
    st.markdown("### 👥 Umlobi wohlelo")
    st.info(
        "**Lolu hlelo lusungulwe ngu:**\n\n"
        "🎓 **Mthuli Buthelezi**\n\n"
        "🎓 **Isikhungo Sezobuchwepheshe Boluntu**\n\n"
        "**ubuchwephesheboluntu@gmail.com**"
    )

    st.markdown("---")
    st.markdown("### ⚙️ Izilungiselelo")

    izindlela_zokubala = st.multiselect(
        "Khetha izindlela zokubala ukufana:",
        options=["Ukusetshenziswa kakhulu kwamagama athize", "Isibalo sokufana kwamagama athize emibhalweni yomibili", "Isibalo esiveza ukufana kwezingxenye ezithile zemibhalo yomibili"],
        default=["Ukusetshenziswa kakhulu kwamagama athize", "Isibalo sokufana kwamagama athize emibhalweni yomibili", "Isibalo esiveza ukufana kwezingxenye ezithile zemibhalo yomibili"],
        help="Ungakhetha noma iyiphi indlela yokubala ukuze uqhathanise ukufana kwemibhalo.",
    )

    susa_amagama_ajwayelekile = st.checkbox(
        "Susa amagama ajwayelekile (stopwords)",
        value=True,
        help="Amagama afana no- 'na', 'futhi', 'kodwa' njll. azosuswa ukuze "
        "kubalwe kuphela amagama abalulekile.",
    )

    inani_lamagama_avamile = st.slider(
        "Inani lamagama avamile okuvezwa:",
        min_value=5, max_value=50, value=15, step=5,
    )

    if not SKLEARN_AVAILABLE:
        st.warning(
            "⚠️ I-scikit-learn ayikatholakali. Indlela ye-TF-IDF Cosine "
            "Similarity ngeke isebenze. Faka ngalo myalo: `pip install scikit-learn`"
        )

# ============================================================
# UKUNGENISA IMIBHALO (Text input section)
# ============================================================
st.markdown("## 📝 Faka Imibhalo Ozoyiqhathanisa")

tab1, tab2 = st.tabs(["✍️ Bhala noma Namathisela Umbhalo", "📁 Faka Izigudlo Zemibhalo"])

umbhalo_wokuqala = ""
umbhalo_wesibili = ""

with tab1:
    ikholomu1, ikholomu2 = st.columns(2)
    with ikholomu1:
        st.markdown("#### Umbhalo Wokuqala")
        umbhalo_wokuqala_paste = st.text_area(
            "Namathisela noma bhala umbhalo wokuqala lapha:",
            height=250,
            key="umbhalo1_paste",
            placeholder="Bhala noma namathisela umbhalo wesiZulu lapha...",
        )
    with ikholomu2:
        st.markdown("#### Umbhalo Wesibili")
        umbhalo_wesibili_paste = st.text_area(
            "Namathisela noma bhala umbhalo wesibili lapha:",
            height=250,
            key="umbhalo2_paste",
            placeholder="Bhala noma unamathisele umbhalo wesiZulu lapha...",
        )

with tab2:
    ikholomu1, ikholomu2 = st.columns(2)
    with ikholomu1:
        st.markdown("#### Isigudlo Sokuqala")
        ifayela_1 = st.file_uploader(
            "Faka isigudlo esiyi-.txt sokuqala:", type=["txt"], key="isigudlo1"
        )
        umbhalo_wokuqala_ifayela = funda_ifayela(ifayela_1) if ifayela_1 else ""
        if umbhalo_wokuqala_ifayela:
            st.text_area(
                "Okuqukethwe (kuyabuyekezwa):",
                value=umbhalo_wokuqala_ifayela,
                height=180,
                key="preview1",
                disabled=True,
            )
    with ikholomu2:
        st.markdown("#### Isiguldo Sesibili")
        ifayela_2 = st.file_uploader(
            "Faka isigudlo esiyi-.txt sesibili:", type=["txt"], key="isigudlo2"
        )
        umbhalo_wesibili_ifayela = funda_ifayela(ifayela_2) if ifayela_2 else ""
        if umbhalo_wesibili_ifayela:
            st.text_area(
                "Okuqukethwe (kuyabuyekezwa):",
                value=umbhalo_wesibili_ifayela,
                height=180,
                key="preview2",
                disabled=True,
            )

# Khetha umthombo wombhalo ozosetshenziswa - okulayishiwe kuqala uma kukhona,
# uma kungekho kusetshenziswa okunamathiselwe.
umbhalo_wokuqala = umbhalo_wokuqala_ifayela.strip() or umbhalo_wokuqala_paste.strip()
umbhalo_wesibili = umbhalo_wesibili_ifayela.strip() or umbhalo_wesibili_paste.strip()

st.markdown("---")

# ============================================================
# INKINOBHO YOKUBALA (Calculate button)
# ============================================================
ikholomu_button = st.columns([1, 2, 1])
with ikholomu_button[1]:
    qala_ukubala = st.button(
        "🔍 Bala Ukufana Kwemibhalo", use_container_width=True, type="primary"
    )

# ============================================================
# IMIPHUMELA (Results section)
# ============================================================
if qala_ukubala:
    if not umbhalo_wokuqala or not umbhalo_wesibili:
        st.error(
            "⚠️ Sicela unamathisele noma ulayishe yomibili imibhalo "
            "ngaphambi kokuba ubala."
        )
    elif not izindlela_zokubala:
        st.error("⚠️ Sicela ukhethe okungenani indlela eyodwa yokubala ukufana kwemibhalo.")
    else:
        with st.spinner("Ukubala ukufana kwemibhalo... Sicela ulinde..."):
            umbhalo1_hlanziwe = hlanza_umbhalo(umbhalo_wokuqala, susa_amagama_ajwayelekile)
            umbhalo2_hlanziwe = hlanza_umbhalo(umbhalo_wesibili, susa_amagama_ajwayelekile)

            imiphumela = {}
            if "Ukusetshenziswa kakhulu kwamagama athize" in izindlela_zokubala:
                imiphumela["TF-IDF Cosine Similarity"] = tfidf_cosine_similarity(
                    umbhalo1_hlanziwe, umbhalo2_hlanziwe
                )
            if "Isibalo sokufana kwamagama athize emibhalweni yomibili" in izindlela_zokubala:
                imiphumela["Jaccard Similarity"] = jaccard_similarity(
                    umbhalo1_hlanziwe, umbhalo2_hlanziwe
                )
            if "Isibalo esiveza ukufana kwezingxenye ezithile zemibhalo yomibili" in izindlela_zokubala:
                imiphumela["Sequence Matcher"] = sequence_matcher_similarity(
                    umbhalo1_hlanziwe, umbhalo2_hlanziwe
                )

        st.markdown("## 📊 Imiphumela ")

        # Isilinganiso esiphelele (average across chosen methods)
        isilinganiso_esiphelele = round(
            sum(imiphumela.values()) / len(imiphumela), 2
        ) if imiphumela else 0.0

        ikholomu_metrics = st.columns(len(imiphumela) + 1)
        with ikholomu_metrics[0]:
            st.metric("📈 Isilinganiso Esiphelele", f"{isilinganiso_esiphelele}%")
        for idx, (igama_lendlela, inani) in enumerate(imiphumela.items(), start=1):
            with ikholomu_metrics[idx]:
                st.metric(igama_lendlela, f"{inani}%")

        st.info(chaza_izinga(isilinganiso_esiphelele))

        # Ishadi lokuqhathanisa (bar chart)
        st.markdown("### 📉 Ukuqhathanisa Izindlelo Zokubala")
        idata_yeshadi = pd.DataFrame(
            {"Indlela": list(imiphumela.keys()), "Iphesenti (%)": list(imiphumela.values())}
        ).set_index("Indlela")
        st.bar_chart(idata_yeshadi)

        st.markdown("---")

        # Izibalo ezengeziwe zombhalo (text stats)
        st.markdown("### 📋 Imininingwane Yemibhalo")
        ikholomu_stats = st.columns(2)
        with ikholomu_stats[0]:
            st.markdown("**Umbhalo Wokuqala**")
            st.write(f"- Inani lamagama: **{bala_amagama(umbhalo_wokuqala)}**")
            st.write(f"- Inani lezinhlamvu: **{len(umbhalo_wokuqala)}**")
            st.write(f"- Amagama angafani: **{len(set(umbhalo1_hlanziwe.split()))}**")
        with ikholomu_stats[1]:
            st.markdown("**Umbhalo Wesibili**")
            st.write(f"- Inani lamagama: **{bala_amagama(umbhalo_wesibili)}**")
            st.write(f"- Inani lezinhlamvu: **{len(umbhalo_wesibili)}**")
            st.write(f"- Amagama angafani: **{len(set(umbhalo2_hlanziwe.split()))}**")

        # Amagama avamile (common words)
        st.markdown("### 🔤 Amagama Avamile Kuyo Yomibili Imibhalo")
        uhlu_lwamagama, inani_liphelele = amagama_avamile(
            umbhalo1_hlanziwe, umbhalo2_hlanziwe, inani_lamagama_avamile
        )
        if uhlu_lwamagama:
            st.write(
                f"Kutholakale amagama angu- **{inani_liphelele}** avamile "
                f"(kuvezwa okuncike ku- {inani_lamagama_avamile} kuqala):"
            )
            st.write(", ".join(f"`{igama}`" for igama in uhlu_lwamagama))
        else:
            st.write("Awekho amagama avamile atholakele phakathi kwemibhalo yomibili.")

        # Ithebula lokufingqa (summary table)
        with st.expander("📄 Bona umfanekiso oveza imiphumela"):
            idata_yetafula = pd.DataFrame(
                {
                    "Indlela Yokubala": list(imiphumela.keys()),
                    "Iphesenti Lokufana Kwemibhalo (%)": list(imiphumela.values()),
                }
            )
            st.dataframe(idata_yetafula, use_container_width=True, hide_index=True)

            # Khiqiza i-CSV engalandwa
            i_csv = idata_yetafula.to_csv(index=False).encode("utf-8")
            st.download_button(
                "⬇️ Landa Imiphumela (CSV)",
                data=i_csv,
                file_name="imiphumela_yokufana_kwemibhalo.csv",
                mime="text/csv",
            )

else:
    st.markdown(
        "ℹ️ Faka imibhalo emibili (ngokuyinamathisela noma ngokulayisha isigudlo"
        "isigudlo se-.txt) bese uchofoza inkinobho ethi **'Bala Ukufana "
        "Kwemibhalo'** ukuze uqale ukubala ukufana kwamagama."
    )

# ============================================================
# Footer
# ============================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p><strong>🔬 Uhlelo LwesiZulu Lokukhiqiza Isibalo Sokufana Kwemibhalo</strong></p>
    <p><em>Uhlelo Lwesizindalwazi Lokucwaninga kanye Nokufunda Ulimi LwesiZulu</em></p>
</div>
""", unsafe_allow_html=True)
