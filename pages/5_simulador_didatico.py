import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import aplicar_estilos

st.set_page_config(page_title="Simulador Didático", layout="wide")
aplicar_estilos()

st.title("Simulador Didático IS-LM")

c1, c2 = st.columns([1, 3])
with c1:
    st.subheader("Configuração do Choque")
    tipo_pol = st.radio("Tipo de Política", ["Fiscal", "Monetária"])
    dir_pol = st.radio("Direção", ["Expansionista", "Contracionista"])

with c2:
    y_base = np.linspace(0, 100, 100)
    is_0 = 100 - y_base
    lm_0 = 0.5 * y_base
    
    is_1 = is_0.copy()
    lm_1 = lm_0.copy()
    
    if tipo_pol == "Fiscal" and dir_pol == "Expansionista":
        is_1 = 120 - y_base
        titulo = "Expansão Fiscal (G↑ ou T↓)"
    elif tipo_pol == "Fiscal" and dir_pol == "Contracionista":
        is_1 = 80 - y_base
        titulo = "Contração Fiscal (G↓ ou T↑)"
    elif tipo_pol == "Monetária" and dir_pol == "Expansionista":
        lm_1 = 0.5 * y_base - 20
        titulo = "Expansão Monetária (M↑)"
    else:
        lm_1 = 0.5 * y_base + 20
        titulo = "Contração Monetária (M↓)"
        
    def inter(line1, line2):
        idx = np.argmin(np.abs(line1 - line2))
        return y_base[idx], line1[idx]
        
    y_a, r_a = inter(is_0, lm_0)
    y_c, r_c = inter(is_1, lm_1)
    
    if tipo_pol == "Fiscal":
        y_b, r_b = y_c, r_a 
    else:
        y_b, r_b = y_a, r_c 
        
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y_base, y=is_0, mode='lines', name='IS_0', line=dict(color='#3498db')))
    fig.add_trace(go.Scatter(x=y_base, y=lm_0, mode='lines', name='LM_0', line=dict(color='#e74c3c')))
    
    if tipo_pol == "Fiscal":
        fig.add_trace(go.Scatter(x=y_base, y=is_1, mode='lines', name='IS_1', line=dict(color='#3498db', dash='dash')))
    else:
        fig.add_trace(go.Scatter(x=y_base, y=lm_1, mode='lines', name='LM_1', line=dict(color='#e74c3c', dash='dash')))
        
    fig.add_trace(go.Scatter(x=[y_a], y=[r_a], mode='markers+text', name='A', text=['A'], textposition='bottom left', marker=dict(size=12, color='#3498db')))
    fig.add_trace(go.Scatter(x=[y_b], y=[r_b], mode='markers+text', name='B', text=['B'], textposition='top right', marker=dict(size=12, color='#f39c12')))
    fig.add_trace(go.Scatter(x=[y_c], y=[r_c], mode='markers+text', name='C', text=['C'], textposition='bottom right', marker=dict(size=12, color='#2ecc71')))
    
    fig.add_annotation(x=y_b, y=r_b, ax=y_a, ay=r_a, xref='x', yref='y', axref='x', ayref='y', showarrow=True, arrowhead=2, arrowcolor='#f39c12')
    fig.add_annotation(x=y_c, y=r_c, ax=y_b, ay=r_b, xref='x', yref='y', axref='x', ayref='y', showarrow=True, arrowhead=2, arrowcolor='#2ecc71')
    
    fig.update_layout(title=titulo, xaxis_title="Produto (Y)", yaxis_title="Taxa de Juros (r)", showlegend=True, xaxis=dict(showticklabels=False), yaxis=dict(showticklabels=False))
    st.plotly_chart(fig, use_container_width=True)