#Importando bibliotecas
from pyfirmata import Arduino, util
import streamlit as st
import time


#Cor dos botões
st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: #1E88E5; /* azul tecnológico */
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 12em;
    }
    div.stButton > button:hover {
        background-color: #0D47A1;
        color: #E3F2FD;
    }
    </style>
    """, unsafe_allow_html=True)

#Configurando a página
st.set_page_config(page_title="Arduino e Python",page_icon="python_arduino.png")

#Evitando que o streamlit reinicie a conexão com o arduino
if "porta" not in st.session_state:
    st.session_state.porta = Arduino("/dev/ttyUSB1")
    st.success("Conectado ao Arduino!")

porta = st.session_state.porta

#Layout inicial
col1,col2 = st.columns([5,3])

with col1:
    st.title("Interface Web Arduino")
with col2:
    st.image("python_arduino.png")

#Painel de controle
st.markdown("### Painel de controle")

st.write("Este é um painel de controle que permite controlar o Arduino via dashboard.",
         " Para testar, clique nos boõtes abaixo: ")

# Botões
bot1,bot2,bot3 = st.columns(3)
with bot1:
    botao_led_1 = st.button("Ligar",icon="🟢")
with bot2:
    botao_led_2 = st.button("Ligar",icon='🔴')
with bot3:
    botao_led_3 = st.button("Ligar",icon='🟡')

# Ligando leds
if botao_led_1:
    porta.digital[4].write(1)


if botao_led_2:
    porta.digital[7].write(1)

if botao_led_3:
    porta.digital[8].write(1)

set_led1,set_led2,set_led3 = st.columns(3)

bot4,bot5,bot6 = st.columns(3)

with bot4:
    set_led_1 = st.button("Desligar",icon='🟢')

with bot5:
    set_led_2 = st.button("Desligar",icon='🔴')

with bot6:
    set_led_3 = st.button("Desligar",icon='🟡')

# Setando leds
if set_led_1:
    porta.digital[4].write(0)

if set_led_2:
    porta.digital[7].write(0)

if set_led_3:
    porta.digital[8].write(0)


#porta.digital[7].write(1)  # liga
#time.sleep(0.5)
#porta.digital[7].write(0)  # desliga
#time.sleep(0.5)