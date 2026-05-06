import streamlit as st

def aplicar_estilos():
    # estilos globais para responsividade aos temas claro/escuro
    st.markdown("""
        <style>
        /* ajustando os cards de metrica para se adaptarem dinamicamente */
        div[data-testid="metric-container"] {
            background-color: rgba(150, 150, 150, 0.1);
            border: 1px solid rgba(150, 150, 150, 0.3);
            padding: 15px;
            border-radius: 8px;
        }
        </style>
    """, unsafe_allow_html=True)