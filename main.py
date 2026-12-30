import streamlit as st
from src.dashboard import data_chat, main

st.navigation([
    st.Page(main, title="Painel", icon=":material/space_dashboard:"),
    st.Page(data_chat, title="Converse com os dados", icon=":material/forum:"),
]).run()