import streamlit as st
from urllib.parse import quote

# Configuração da Página
st.set_page_config(page_title="Cadastro de Cliente - Daniel Lima", page_icon="🏠")

# Título e Logo (Simulado com texto)
st.title("🏠 Ficha de Cadastro")
st.markdown("**Daniel Rodrigues de Lima - Engenharia Civil**")
st.write("Por favor, preencha os dados abaixo para elaboração do contrato.")
st.markdown("---")

# --- FORMULÁRIO ---
with st.form("ficha_cadastral"):
    st.subheader("1. Dados Pessoais")
    nome = st.text_input("Nome Completo")
    col1, col2 = st.columns(2)
    with col1:
        nacionalidade = st.text_input("Nacionalidade", value="Brasileira")
        estado_civil = st.selectbox("Estado Civil", ["Solteiro(a)", "Casado(a)", "Divorciado(a)", "Viúvo(a)"])
    with col2:
        profissao = st.text_input("Profissão")
        data_nasc = st.date_input("Data de Nascimento", format="DD/MM/YYYY")

    col3, col4 = st.columns(2)
    with col3:
        cpf = st.text_input("CPF")
    with col4:
        rg = st.text_input("RG e Órgão Emissor")

    st.markdown("---")
    st.subheader("2. Endereço Residencial")
    endereco = st.text_input("Rua, Número e Complemento")
    col5, col6, col7 = st.columns(3)
    with col5:
        bairro = st.text_input("Bairro")
    with col6:
        cidade = st.text_input("Cidade")
    with col7:
        cep = st.text_input("CEP")

    st.markdown("---")
    st.subheader("3. Dados da Obra / Terreno")
    endereco_obra = st.text_input("Endereço do Terreno (se diferente do residencial)")
    topografia = st.radio("Possui Levantamento Topográfico?", ["Sim", "Não"])

    # Botão de envio do formulário
    submitted = st.form_submit_button("Gerar Dados para Envio")

# --- LÓGICA DE ENVIO ---
if submitted:
    if not nome or not cpf or not endereco:
        st.error("Por favor, preencha pelo menos o Nome, CPF e Endereço.")
    else:
        # Formata a mensagem para o WhatsApp
        mensagem = f"""
*NOVO CADASTRO DE CLIENTE* 🏠

*1. Pessoais*
Nome: {nome}
CPF: {cpf} | RG: {rg}
Nasc: {data_nasc}
Civil: {estado_civil} | Prof: {profissao}
Nacionalidade: {nacionalidade}

*2. Endereço*
{endereco}
{bairro} - {cidade} - {cep}

*3. Obra*
Local: {endereco_obra}
Topografia: {topografia}
"""
        # Seu número aqui (DDD + Número) - APENAS NÚMEROS
        meu_numero = "5521SEUNUMEROAQUI" 
        
        # Cria o link do WhatsApp
        url_wpp = f"https://wa.me/{meu_numero}?text={quote(mensagem)}"

        st.success("✅ Dados preenchidos com sucesso!")
        st.markdown("Clique no botão abaixo para enviar os dados diretamente para o meu WhatsApp:")
        
        # Botão final que abre o WhatsApp
        st.link_button("📲 Enviar Cadastro pelo WhatsApp", url_wpp)