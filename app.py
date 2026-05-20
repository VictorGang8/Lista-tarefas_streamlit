import streamlit as st

# Título principal da aplicação
st.title("Lista de Tarefas")

# Inicializa a lista de tarefas na memória do sistema se ela não existir
if "tarefas" not in st.session_state:
    st.session_state.tarefas = []

# Campo de texto para digitação da nova tarefa
nova_tarefa = st.text_input("Digite uma tarefa")

# Botão para adicionar a tarefa
if st.button("Adicionar"):
    # Verifica se o campo não está vazio
    if nova_tarefa != "":
        # Cria o dicionário da tarefa organizada
        tarefa = {
            "nome": nova_tarefa,
            "concluida": False
        }
        # Adiciona a tarefa à lista na memória
        st.session_state.tarefas.append(tarefa)

# Subtítulo da seção de exibição
st.subheader("Minhas tarefas")

# Estrutura de repetição para percorrer todas as tarefas salvas
for i, tarefa in enumerate(st.session_state.tarefas):
    # Divide a tela em duas colunas (proporção 5 para 1)
    col1, col2 = st.columns([5, 1])
    
    # Coluna 1: Checkbox com o nome da tarefa e status de conclusão
    with col1:
        concluida = st.checkbox(
            tarefa["nome"], 
            value=tarefa["concluida"], 
            key=i
        )
        # Atualiza o status diretamente no dicionário da memória
        tarefa["concluida"] = concluida
        
    # Coluna 2: Botão para remover a tarefa correspondente
    with col2:
        if st.button("x", key=f"delete{i}"):
            # Remove a tarefa da posição 'i'
            st.session_state.tarefas.pop(i)
            # Atualiza a tela imediatamente para refletir as mudanças
            st.rerun()