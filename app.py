
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Smart Expense Tracker", page_icon="💰", layout="wide")

FILE = "expenses.csv"

st.title("Smart Personal Expense Tracker")
st.write("Track and understand your daily expenses.")

if os.path.exists(FILE):
    df = pd.read_csv(FILE)
else:
    df = pd.DataFrame(columns=["Date", "Category", "Description", "Amount"])

st.subheader("Add a New Expense")

with st.form("expense_form"):
    date = st.date_input("Expense date")
    category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Education", "Entertainment", "Other"])
    description = st.text_input("Description")
    amount = st.number_input("Amount", min_value=0.0, step=10.0)
    submitted = st.form_submit_button("Add Expense")

if submitted:
    if amount > 0:
        new_expense = pd.DataFrame([{
            "Date": str(date),
            "Category": category,
            "Description": description,
            "Amount": amount
        }])
        df = pd.concat([df, new_expense], ignore_index=True)
        df.to_csv(FILE, index=False)
        st.success("Expense added successfully!")
        st.rerun()
    else:
        st.warning("Please enter an amount greater than zero.")

st.divider()
st.subheader("Expense Summary")

if not df.empty:
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
    total = df["Amount"].sum()

    col1, col2 = st.columns(2)
    col1.metric("Total Expenses", f"₹{total:,.2f}")
    col2.metric("Number of Expenses", len(df))

    st.subheader("Expense History")
    st.dataframe(df, use_container_width=True)

    st.subheader("Category-wise Spending")
    category_totals = df.groupby("Category")["Amount"].sum()

    fig, ax = plt.subplots()
    category_totals.plot(kind="bar", ax=ax)
    ax.set_ylabel("Amount (₹)")
    ax.set_xlabel("Category")
    ax.set_title("Expenses by Category")
    st.pyplot(fig)

    st.subheader("Monthly Spending")
    df["Date"] = pd.to_datetime(df["Date"])
    monthly = df.groupby(df["Date"].dt.to_period("M"))["Amount"].sum()
    st.bar_chart(monthly)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Expense Report", csv, "expenses.csv", "text/csv")
else:
    st.info("No expenses added yet. Add your first expense above!")

