import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import aplicar_estilos

st.set_page_config(page_title="Funções Macroeconômicas", layout="wide")
aplicar_estilos()

st.title("Funções Macroeconômicas")
st.markdown("Cada parâmetro alterado aqui atualiza as funções de consumo e poupança automaticamente.")

st.subheader("Abordagem Teórica")
abordagem = st.radio("Selecione:", ["Keynesiana", "Clássica"], horizontal=True)

if abordagem == "Keynesiana":
    st.info("Keynesiana: Demanda efetiva determina o produto. Rigidezes nominais. Desemprego involuntário possível. Política fiscal eficaz.")
else:
    st.info("Clássica: Oferta cria sua própria demanda (Lei de Say). Preços flexíveis. Pleno emprego. Política fiscal ineficaz para alterar o produto real.")

col_params, col_graficos = st.columns([1, 2])

with col_params:
    c0 = st.slider("Consumo Autônomo (c0)", 0.0, 500.0, 100.0, 10.0)
    c1 = st.slider("Propensão Marginal a Consumir (c1)", 0.1, 0.99, 0.75, 0.01)
    t_tax = st.slider("Impostos (T)", 0.0, 500.0, 200.0, 10.0)
    
    mult_g = 1 / (1 - c1)
    mult_t = -c1 / (1 - c1)
    
    st.metric("Multiplicador Fiscal (ΔY/ΔG)", f"{mult_g:.3f}")
    st.metric("Multiplicador de Impostos (ΔY/ΔT)", f"{mult_t:.3f}")
    
    st.markdown(f"**Equação do Consumo:** C = {c0} + {c1} * (Y - {t_tax})")
    st.markdown(f"**Identidade da Poupança:** S = Y - T - C = -{c0} + {(1-c1):.2f} * (Y - {t_tax})")

with col_graficos:
    y_vals = np.linspace(0, 2000, 100)
    c_vals = c0 + c1 * (y_vals - t_tax)
    s_vals = y_vals - t_tax - c_vals
    
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=y_vals, y=c_vals, mode='lines', name='C(Y)', line=dict(color='#3498db')))
    fig1.add_trace(go.Scatter(x=y_vals, y=y_vals, mode='lines', name='Yd (45°)', line=dict(color='gray', dash='dash')))
    fig1.update_layout(title="Função Consumo C(Y)", xaxis_title="Renda (Y)", yaxis_title="Consumo (C)", height=350, margin=dict(l=20, r=20, t=40, b=20))
    
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=y_vals, y=s_vals, mode='lines', name='S(Y)', line=dict(color='#2ecc71')))
    fig2.update_layout(title="Função Poupança S(Y)", xaxis_title="Renda (Y)", yaxis_title="Poupança (S)", height=350, margin=dict(l=20, r=20, t=40, b=20))
    
    col_g1, col_g2 = st.columns(2)
    col_g1.plotly_chart(fig1, use_container_width=True)
    col_g2.plotly_chart(fig2, use_container_width=True)