import streamlit as st
import pandas as pd
from datetime import datetime

# Configuração da Página
st.set_page_config(page_title="Padaria Digital", page_icon="🥖")

# Simulação de Base de Dados (Em produção, usaríamos um banco de dados real)
DATA_FILE = "encomendas.csv"

def guardar_encomenda(nome, produto, qtd):
    nova_linha = pd.DataFrame([[datetime.now(), nome, produto, qtd]], 
                              columns=['Data', 'Cliente', 'Produto', 'Quantidade'])
    nova_linha.to_csv(DATA_FILE, mode='a', header=not pd.io.common.file_exists(DATA_FILE), index=False)

# --- INTERFACE ---
st.title("🥖 A Minha Padaria")

aba1, aba2 = st.tabs(["Fazer Encomenda", "Painel de Controlo (Dono)"])

with aba1:
    st.header("Faça o seu pedido")
    nome = st.text_input("Seu Nome")
    produto = st.selectbox("O que deseja?", ["Pão de Mafra", "Pão de Rio Maior", "Croissant", "Pastel de Nata"])
    quantidade = st.number_input("Quantidade", min_value=1, step=1)
    
    if st.button("Enviar Encomenda"):
        if nome:
            guardar_encomenda(nome, produto, quantidade)
            st.success(f"Obrigado {nome}! Encomenda de {quantidade} {produto}(s) registada.")
        else:
            st.error("Por favor, introduza o seu nome.")

with aba2:
    st.header("Gestão de Produção")
    password = st.text_input("Senha de Acesso", type="password")
    
    if password == "1234": # Exemplo de senha simples
        if pd.io.common.file_exists(DATA_FILE):
            df = pd.read_csv(DATA_FILE)
            st.subheader("Total para Produzir:")
            resumo = df.groupby('Produto')['Quantidade'].sum()
            st.table(resumo)
            
            st.subheader("Lista Detalhada:")
            st.dataframe(df.sort_values(by='Data', ascending=False))
        else:
            st.info("Ainda não existem encomendas hoje.")
