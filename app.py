import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Nome do arquivo de banco de dados local
FILE_NAME = "fechamento_contabil.csv"

# --- CONFIGURAÇÃO DAS ATIVIDADES ---
# Podes editar esta lista à vontade
ATIVIDADES = [
   "Conciliação Bancária", "Fornecedor", "Contas a Receber", "Repasse", "Faturamento", "Reclassificações APP", "Depreciação e Amortização", "IFRS16", "Folha", "Impostos", "CMV", "Estoque", "Custos-Gráfico", "Custos-Editorial"
]

# Inicializa o CSV se não existir
if not os.path.exists(FILE_NAME):
    pd.DataFrame(columns=["Atividade", "Inicio", "Fim", "Duracao"]).to_csv(FILE_NAME, index=False)

st.set_page_config(page_title="Controlo de Fechamento", page_icon="⏱️")
st.title("⏱️ Apontamento_Fechamento Contábil")

# Interface de Seleção
atividade_sel = st.selectbox("Selecione a Atividade:", ATIVIDADES)

col1, col2 = st.columns(2)

with col1:
    if st.button("▶️ Iniciar", use_container_width=True):
        st.session_state['inicio'] = datetime.now()
        st.info(f"Iniciado às {st.session_state['inicio'].strftime('%H:%M:%S')}")

with col2:
    if st.button("✅ Concluir", use_container_width=True):
        if 'inicio' in st.session_state:
            fim = datetime.now()
            inicio = st.session_state['inicio']
            
            # Cálculo da Duração
            duracao = str(fim - inicio).split(".")[0] # Formato HH:MM:SS

            # Salvar no CSV
            novo_registro = {
                "Atividade": atividade_sel,
                "Inicio": inicio.strftime("%d/%m %H:%M:%S"),
                "Fim": fim.strftime("%d/%m %H:%M:%S"),
                "Duracao": duracao
            }
            
            df_historico = pd.read_csv(FILE_NAME)
            df_historico = pd.concat([df_historico, pd.DataFrame([novo_registro])], ignore_index=True)
            df_historico.to_csv(FILE_NAME, index=False)
            
            st.success(f"Concluído! Duração: {duracao}")
            st.balloons()
        else:
            st.error("Erro: Clique em 'Iniciar' antes de concluir!")

# Exibição do Histórico
st.divider()
st.subheader("📊 Histórico de Atividades")

if os.path.exists(FILE_NAME):
    dados = pd.read_csv(FILE_NAME)
    if not dados.empty:
        st.dataframe(dados, use_container_width=True)
        
        # Botão para limpar (opcional)
        if st.button("🗑️ Limpar Histórico"):
            os.remove(FILE_NAME)
            st.rerun()
    else:
        st.write("Nenhum registo encontrado.")