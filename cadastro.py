import streamlit as st
import requests
from datetime import datetime

# Configuração da Página
st.set_page_config(page_title="Cadastro Daniel Lima", page_icon="🏗️")

st.title("🏗️ Cadastro de Cliente")
st.markdown("**Daniel Rodrigues de Lima - Engenharia Civil**")

# --- FORMULÁRIO ---
with st.form("ficha_cadastral"):
    st.subheader("Dados do Cliente")
    nome = st.text_input("Nome Completo")
    
    col1, col2 = st.columns(2)
    with col1:
        cpf = st.text_input("CPF")
        estado_civil = st.selectbox("Estado Civil", ["Solteiro(a)", "Casado(a)", "Divorciado(a)", "Viúvo(a)"])
    with col2:
        telefone = st.text_input("Celular / WhatsApp")
        profissao = st.text_input("Profissão")

    endereco = st.text_input("Endereço Residencial")
    endereco_obra = st.text_input("Endereço da Obra")

    # Botão de envio
    submitted = st.form_submit_button("💾 Salvar Cadastro")

# --- ENVIO PARA A PLANILHA ---
if submitted:
    if not nome or not cpf:
        st.error("Preencha pelo menos Nome e CPF.")
    else:
        # SEU LINK DO SHEETDB AQUI:
        url_sheetdb = "https://sheetdb.io/api/v1/xneiqlmkl7s4u"
        
        # Pega a data de hoje
        data_hoje = datetime.now().strftime("%d/%m/%Y %H:%M")

        # Dados organizados igualzinho ao cabeçalho da planilha
        dados = {
            "Data": data_hoje,
            "Nome": nome,
            "CPF": cpf,
            "Telefone": telefone,
            "Profissao": profissao,
            "Estado_Civil": estado_civil,
            "Endereco": endereco,
            "Obra": endereco_obra
        }

        # Envia para a planilha
        try:
            response = requests.post(url_sheetdb, json=dados)
            if response.status_code == 201:
                st.success("✅ Cadastro salvo com sucesso! Já está no seu computador.")
            else:
                st.error("Erro ao salvar na planilha.")
        except:
            st.error("Erro de conexão.")
