import streamlit as st

st.title("Sistema de Vendas")

produto = st.text_input("Nome do produto")
preco = st.number_input("Preço unitário", min_value=0.0)
quantidade = st.number_input("Quantidade", min_value=1)
desconto = st.number_input("Desconto (%)", min_value=0.0, max_value=100.0)

def calcular_venda(preco, quantidade, desconto):
    subtotal = preco * quantidade
    return subtotal - (subtotal * desconto / 100)

if st.button("Finalizar venda"):
    total = calcular_venda(preco, quantidade, desconto)
    st.write("Produto:", produto)
    st.metric("Total da venda", f"R$ {total:.2f}")
    st.success("Venda finalizada com sucesso!")
