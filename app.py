import streamlit as st

st.title("My Expense Tracker")

st.write("Welcome to my Expense Tracker!")

st.header("Add a New Expense")

with st.form("expense_form"):

    name = st.text_input("Expense Name")

    price = st.number_input(
        "Expense Amount",
        min_value=0.0,
        step=10.0
    )

    date = st.date_input("Expense Date")

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Bills", "Other"]
    )

    description = st.text_area("Description")

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        st.write("Expense Name:", name)
        st.write("Amount:", price)
        st.write("Date:", date)
        st.write("Category:", category)
        st.write("Description:", description)