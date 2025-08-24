import streamlit as st
import langchain_helper as lh

st.title("Restaurant Name Generator")
cuisine = st.sidebar.selectbox("Pick a cuisine", ("Indian", "American", "Mexican", "Italian"))

if cuisine:
    restaurant_name, menu_items = lh.generate_restaurant_name_and_items(cuisine)
    st.header(restaurant_name)
    st.write("Menu Items")
    for item in menu_items.strip().split(","):
        st.write("-", item)