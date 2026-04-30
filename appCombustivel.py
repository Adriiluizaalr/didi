import streamlit as st 
st.title ('calculadora de combustivel')
# quando vale a pena escolher etanol ao inves de gasolina?
etanol = 0.1
gasolina = 0.1
etanol = st.number_input('digite o valor do etanol', min_value = 0.0)  
gasolina = st.number_input('digite o valor da gasolina', min_value = 0.0) 


resultado = etanol/gasolina
if resultado <0.70:
    mg = 'abasteça com etanol chefe'
else:
    mg = 'abasteça com gasolina chefe' 

if st.button('resolver'):
    st.success(mg)

