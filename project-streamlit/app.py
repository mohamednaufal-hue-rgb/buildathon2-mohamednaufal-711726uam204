"""
My Buildathon 2 project (Streamlit)
TODO: EXPENSE TRACKER

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

# ---------- 1. Page setup ----------
# TODO: your app's name and an emoji
st.set_page_config(page_title="Expense Tracker", page_icon="💰",layout="wide")


# ---------- 2. Memory (session_state) ----------
# Everything your app must REMEMBER between clicks goes here.
# (Remember: every click reruns this whole file from the top.)
# TODO: add what your app needs, e.g. st.session_state.score = 0
if "entries" not in st.session_state:
    st.session_state.entries = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About Expense Tracker")
    st.write("This application helps users track and manage their daily expenses.")
    st.write("Developed by:Mohamed Naufal P")


# ---------- 4. Title ----------
st.title("💰Expense Tracker")
st.caption("Track your daily expenses and manage your money wisely")


# ---------- 5. Inputs ----------
# TODO: replace with your inputs (text_input, number_input, selectbox, slider...)
if "entries" not in st.session_state:
    st.session_state.entries=[]
expense_name=st.text_input("Expense Name")
amount=st.number_input(
    "Amount(₹)",min_value=0.0,
    step=10.0
)
category=st.selectbox(
    "Category",["Food","Travel","Shopping","Education","Bills","Other"]
)
expense_date=st.date_input("Expense Date")
description=st.text_input("Description")

# ---------- 6. Action + logic ----------
# TODO: replace with what should happen when the user clicks
if st.button("Add"):
    if not expense_name.strip():
        st.warning("Please enter an expense name.")
    elif amount<=0:
        st.warning("Please enetr a valid amount.")
    else:
        expense={
            "name":expense_name,
            "amount":amount,
            "category":category,
            "date":expense_date,
            "description":description
        }
        st.session_state.entries.append(expense)
        st.success(f"Added successfully:{expense_name}")


# ---------- 7. Output ----------
# TODO: show your results: st.write, st.metric, st.table, st.bar_chart...
st.subheader("Your Expenses")
if st.session_state.entries:
    st.write("Here are your recorded expenses:")
    st.table(st.session_state.entries)
    total=sum(
        item["amount"]
        for item in st.session_state.entries
    )
    st.metric("Total Expenses",f"₹{total:.2f}")
    import pandas as pd
    df=pd.DataFrame(st.session_state.entries)
    category_total=df.groupby("category")["amount"].sum()
    st.bar_chart(category_total)
else:
    st.info("No expenses added yet.")