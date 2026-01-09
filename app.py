import streamlit as st

st.set_page_config(page_title="UAS Kriptografi")

st.title("Digital Signature RSA dengan QR")

tab1, tab2 = st.tabs(["Pengirim", "Penerima"])

with tab1:
    st.write("Halaman Pengirim")

with tab2:
    st.write("Halaman Penerima")
