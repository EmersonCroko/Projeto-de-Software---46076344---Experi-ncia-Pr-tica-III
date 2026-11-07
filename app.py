import streamlit as st

st.set_page_config(page_title="Calculadora Acessível", page_icon="🧮")

if 'font_size' not in st.session_state:
    st.session_state.font_size = 16

def aumentar_fonte():
    st.session_state.font_size += 4

def diminuir_fonte():
    if st.session_state.font_size > 12:
        st.session_state.font_size -= 4

def limpar_campos():
    st.session_state.valor_a = 0.0
    st.session_state.valor_b = 0.0

st.markdown(f"""
    <style>
    .stApp {{
        font-size: {st.session_state.font_size}px;
    }}
    div[data-testid="stMarkdownContainer"] p {{
        font-size: {st.session_state.font_size}px !important;
    }}
    .stButton button {{
        font-size: {st.session_state.font_size}px !important;
        width: 100%;
    }}
    .stNumberInput input {{
        font-size: {st.session_state.font_size}px !important;
    }}
    </style>
""", unsafe_allow_html=True)

st.title("🧮 Calculadora de Soma Acessível")

col1, col2 = st.columns(2)
with col1:
    valor_a = st.number_input("Valor A:", value=0.0, step=1.0, key="valor_a")
with col2:
    valor_b = st.number_input("Valor B:", value=0.0, step=1.0, key="valor_b")

col_btn1, col_btn2 = st.columns(2)
with col_btn1:
    if st.button("Calcular Soma"):
        resultado = valor_a + valor_b
        st.success(f"Resultado: {resultado}")

with col_btn2:
    if st.button("Limpar"):
        limpar_campos()
        st.rerun()

st.markdown("---")
st.subheader("Acessibilidade")
col_ac1, col_ac2 = st.columns(2)
with col_ac1:
    st.button("A+ (Aumentar Fonte)", on_click=aumentar_fonte)
with col_ac2:
    st.button("A- (Diminuir Fonte)", on_click=diminuir_fonte) 
