import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import aplicar_estilos

st.set_page_config(page_title="AD-AS e Phillips", layout="wide")
aplicar_estilos()

st.title("Modelo AD-AS e Curva de Phillips")

col1, col2 = st.columns(2)
with col1:
    g = st.slider("Gastos (G)", 100.0, 500.0, 300.0, 10.0)
    m = st.slider("Moeda (M)", 500.0, 1500.0, 1000.0, 10.0)
with col2:
    pe = st.slider("Expectativa de Preços (Pe)", 0.5, 2.0, 1.0, 0.1)
    alpha = st.slider("Sensibilidade dos Preços (α)", 1.0, 10.0, 5.0, 0.5)
    
y_nat = 1000
p_vals = np.linspace(0.1, 2.5, 100)

y_ad = 500 + g + (m / p_vals) * 0.5
y_as_vals = np.linspace(500, 1500, 100)
p_as = pe + alpha * ((y_as_vals - y_nat) / y_nat)

diff = np.abs(y_ad - np.interp(p_vals, p_as, y_as_vals))
idx_eq = np.argmin(diff)
p_eq = p_vals[idx_eq]
y_eq = y_ad[idx_eq]

u_nat = 5.0
u_eq = u_nat - ((y_eq - y_nat) / y_nat) * 10
pi_eq = (p_eq - pe) / pe * 100

fig_adas = go.Figure()
fig_adas.add_trace(go.Scatter(x=y_ad, y=p_vals, mode='lines', name='DA', line=dict(color='#3498db')))
fig_adas.add_trace(go.Scatter(x=y_as_vals, y=p_as, mode='lines', name='OA', line=dict(color='#e74c3c')))
fig_adas.add_trace(go.Scatter(x=[y_eq], y=[p_eq], mode='markers', name='Equilíbrio', marker=dict(size=12, color='white', line=dict(color='black', width=2))))
fig_adas.update_layout(title="Modelo AD-AS", xaxis_title="Produto (Y)", yaxis_title="Nível de Preços (P)", xaxis_range=[500, 1500], yaxis_range=[0, 2.5])

fig_phil = go.Figure()
u_vals = np.linspace(0, 10, 100)
pi_vals = -alpha * (u_vals - u_nat)
fig_phil.add_trace(go.Scatter(x=u_vals, y=pi_vals, mode='lines', name='Phillips', line=dict(color='#9b59b6')))
fig_phil.add_trace(go.Scatter(x=[u_eq], y=[pi_eq], mode='markers', name='Economia Atual', marker=dict(size=12, color='white', line=dict(color='black', width=2))))
fig_phil.update_layout(title="Curva de Phillips", xaxis_title="Desemprego (u %)", yaxis_title="Inflação (π %)")

c1, c2 = st.columns(2)
c1.plotly_chart(fig_adas, use_container_width=True)
c2.plotly_chart(fig_phil, use_container_width=True)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Produto (Y)", f"{y_eq:.2f}")
m2.metric("Preços (P)", f"{p_eq:.2f}")
m3.metric("Desemprego (u)", f"{u_eq:.2f}%")
m4.metric("Inflação (π)", f"{pi_eq:.2f}%")