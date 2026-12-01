import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from pipeline.pipeline import LGPDRecommenderPipeline
from dotenv import load_dotenv

st.set_page_config(
    page_title="LGPD Assistant",
    page_icon="🔒",
    layout="centered"
)

load_dotenv()


@st.cache_resource
def init_pipeline():
    return LGPDRecommenderPipeline()


pipeline = init_pipeline()


st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        text-align: center;
        color: #888;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }

    .search-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .result-box {
        padding: 1.5rem;
        border-radius: 12px;
        background-color: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.2);
        margin-top: 1.5rem;
    }

    .example {
        color: #888;
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">LGPD Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Recomendações de boas práticas em privacidade e proteção '
    'de dados pessoais fundamentadas na LGPD'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="search-title">Como podemos ajudar?</div>',
    unsafe_allow_html=True
)

query = st.text_area(
    label="Consulta",
    placeholder=(
        "Ex.: Minha aplicação coleta dados pessoais dos usuários. "
        "Quais boas práticas devo adotar para proteger esses dados "
        "de acordo com a LGPD?"
    ),
    height=100,
    label_visibility="collapsed"
)

st.markdown(
    '<div class="example">'
    'Exemplos: minimização de dados • tratamento de dados sensíveis • '
    'direitos dos titulares • segurança da informação'
    '</div>',
    unsafe_allow_html=True
)

if st.button(
    "Obter recomendações",
    use_container_width=True,
    type="primary"
):

    if not query.strip():
        st.warning("Digite uma consulta antes de continuar.")

    else:
        with st.spinner("Consultando a LGPD e elaborando recomendações..."):

            response = pipeline.recommend(query)

        st.markdown("### Recomendações")

        st.write(response)


st.divider()

st.caption(
    "Esta ferramenta possui caráter informativo e educacional. "
    "As recomendações não substituem orientação jurídica especializada. "
    "Não insira dados pessoais reais ou informações confidenciais."
)