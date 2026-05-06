import streamlit as st
from utils import aplicar_estilos

# configuracao inicial da pagina principal
st.set_page_config(page_title="Simulador Macroeconômico Integrado", layout="wide")
aplicar_estilos()

st.title("Bem-vindo ao Simulador Macroeconômico Integrado")
st.markdown("""
Este aplicativo reúne diversos modelos macroeconômicos em um só lugar. 
Utilize o **menu lateral** para navegar entre as diferentes simulações:

1. **Funções Macroeconômicas**: Entenda o consumo e a poupança nas abordagens Keynesiana e Clássica.
2. **Modelo IS-LM**: Simule o equilíbrio em uma economia fechada.
3. **Modelo IS-LM-BP**: Analise os impactos de políticas em uma economia aberta (Mundell-Fleming).
4. **Modelo AD-AS e Curva de Phillips**: Explore a relação entre inflação, desemprego e o nível de preços.
5. **Simulador Didático**: Visualize graficamente os choques transitórios e novos equilíbrios.
""")