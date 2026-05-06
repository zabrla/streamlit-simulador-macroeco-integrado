import streamlit as st
import numpy as np
import pandas as pd
from utils import aplicar_estilos

st.set_page_config(page_title="IS-LM-BP Mundell-Fleming", layout="wide")
aplicar_estilos()

st.title("Modelo IS-LM-BP (Mundell-Fleming)")

col_config, col_graf = st.columns([1, 2.5])

with col_config:
    st.subheader("Configurações")
    regime = st.radio("Regime Cambial", ["Flexível", "Fixo"])
    mob = st.select_slider("Mobilidade de Capital", options=['Baixa', 'Média', 'Alta', 'Perfeita'], value='Alta')
    
    gasto_g = st.number_input("Gastos (G)", value=400.0, step=10.0)
    imposto_t = st.number_input("Impostos (T)", value=200.0, step=10.0)
    
    if regime == "Flexível":
        moeda_m = st.number_input("Oferta de Moeda (M)", value=1000.0, step=10.0)
        cambio_e = None
    else:
        cambio_e = st.number_input("Câmbio Fixo (e)", value=2.0, step=0.1)
        moeda_m = None
        
    r_ext = st.number_input("Juros Internacionais (r*)", value=0.05, step=0.01)
    
mob_opcoes = {'Baixa': 100, 'Média': 1000, 'Alta': 5000, 'Perfeita': 1000000}
sigma = mob_opcoes[mob]
c1, i1, k, h, x1, x2, x3, a_aut, y_star = 0.6, 1500, 0.5, 2000, 0.1, 250, 0.1, 800, 2000

if regime == "Flexível":
    a = np.array([[(1 - c1 + x3), i1, -x2], [k, -h, 0], [-x3, sigma, x2]])
    b = np.array([a_aut - c1*imposto_t + gasto_g + x1*y_star, moeda_m, sigma*r_ext - x1*y_star])
else:
    a = np.array([[(1 - c1 + x3), i1, 0], [-x3, sigma, 0], [k, -h, -1]])
    b = np.array([a_aut - c1*imposto_t + gasto_g + x1*y_star + x2*cambio_e, sigma*r_ext - x1*y_star - x2*cambio_e, 0])
    
try:
    solucao = np.linalg.solve(a, b)
    y, r, var_extra = solucao[0], solucao[1], solucao[2]
    e_final = var_extra if regime == "Flexível" else cambio_e
    m_final = moeda_m if regime == "Flexível" else var_extra
    nx = x1*y_star + x2*e_final - x3*y
    cf = sigma*(r - r_ext)
    
    with col_graf:
        st.subheader("Resultados do Equilíbrio")
        r1, r2, r3 = st.columns(3)
        r1.metric("Produto (Y)", f"{y:.2f}")
        r2.metric("Juros (r)", f"{r*100:.2f}%")
        r3.metric("Câmbio (e)" if regime=="Flexível" else "Moeda (M)", f"{e_final:.2f}" if regime=="Flexível" else f"{m_final:.2f}")
        
        df_res = pd.DataFrame({
            "Variável": ["Renda (Y)", "Juros (r)", "Câmbio (e)", "Oferta Moeda (M)", "Saldo Comercial (NX)", "Fluxo Cap. (CF)"],
            "Valor": [f"{y:.2f}", f"{r*100:.2f}%", f"{e_final:.2f}", f"{m_final:.2f}", f"{nx:.2f}", f"{cf:.2f}"]
        })
        st.table(df_res)
except np.linalg.LinAlgError:
    st.error("Erro matemático: O sistema não possui solução para esta combinação.")