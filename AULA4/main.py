# titulo
# input do chat
# a cada ensagem enviada
    # mostrar a mensagem qe o usuario enviou no chat
    # enviar essa mebsame para a IA responder
    # aparece na tela a resposta da IA

# streamlit - frontend e backend

import streamlit as st
from openai import OpenAI


modelo = OpenAI(api_key="chave")

st.write("### ChatBot com IA")

# session_state -> memória do streamlit => dicionario
# role = quem envoiu a mensagem = "função"
# content = texto da mensagem = "conteúdo"

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []


for m in st.session_state["lista_mensagens"]:
    role = m["role"]
    texto = m["content"]
    st.chat_message(role).write(texto)



mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    # user -> ser humano

    # assistant -> IA
    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)

    resposta_modelo = modelo.chat.completions.create(
    messages=st.session_state["lista_mensagens"],
    model="gpt-4o"  # ou "gpt-4o" "gpt-3.5-turbo"
)

    #   Resposta da IA
    print(resposta_modelo)
    resposta_ia = resposta_modelo.choices[0].message.content

    #   exibir a resposta da IA na tela
    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem_ia)

print(st.session_state["lista_mensagens"])







