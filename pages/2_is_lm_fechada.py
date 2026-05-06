import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import aplicar_estilos

st.set_page_config(page_title="IS-LM Economia Fechada", layout="wide")
aplicar_estilos()

st.title("Modelo IS-LM (Economia Fechada)")
st.markdown("Equilíbrio simultâneo entre mercado de bens (IS) e monetário (LM).")

col1, col2 = st.columns(2)
with col1:
    g = st.slider("Gasto do Governo (G)", 0.0, 1000.0, 300.0, 10.0)
    t = st.slider("Impostos (T)", 0.0, 1000.0, 200.0, 10.0)
with col2:
    m = st.slider("Oferta Monetária (M)", 0.0, 2000.0, 1000.0, 10.0)
    p = st.slider("Nível de Preços (P)", 0.5, 3.0, 1.0, 0.1)
    
# parametros fixos
c0, c1, i0, b, k_lm, h_lm = 100, 0.75, 200, 50, 0.5, 100
a_aut = c0 - c1*t + i0 + g

# calculo do equilibrio
y_eq = (a_aut + (b/h_lm)*(m/p)) / ((1-c1) + (b*k_lm)/h_lm)
r_eq = (k_lm*y_eq - (m/p)) / h_lm

c_eq = c0 + c1*(y_eq - t)
i_eq = i0 - b*r_eq
s_eq = y_eq - t - c_eq

y_plot = np.linspace(100, 3000, 200)
r_is = (a_aut - (1-c1)*y_plot) / b
r_lm = (k_lm*y_plot - (m/p)) / h_lm

fig = go.Figure()
fig.add_trace(go.Scatter(x=y_plot, y=r_is, mode='lines', name='IS', line=dict(color='#3498db', width=3)))
fig.add_trace(go.Scatter(x=y_plot, y=r_lm, mode='lines', name='LM', line=dict(color='#e74c3c', width=3)))
fig.add_trace(go.Scatter(x=[y_eq], y=[r_eq], mode='markers', name='Equilíbrio', marker=dict(color='white', size=12, line=dict(color='black', width=2))))

fig.update_layout(xaxis_title="Produto (Y)", yaxis_title="Taxa de Juros (r)", height=450, yaxis_range=[-10, 10], xaxis_range=[100, 2500])
st.plotly_chart(fig, use_container_width=True)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Produto (Y*)", f"{y_eq:.2f}")
m2.metric("Juros (r*)", f"{r_eq:.2f}%")
m3.metric("Consumo (C)", f"{c_eq:.2f}")
m4.metric("Investimento (I)", f"{i_eq:.2f}")