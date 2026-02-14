import streamlit as st
import requests
import pandas as pd

API = "http://127.0.0.1:8000"

st.title("Expense Tracker")

page = st.sidebar.selectbox("Choose page", ["Add Expense", "Manage Expenses"])

if page == "Add Expense":
    st.header("Add New Expense")
    title = st.text_input("Title")
    amount = st.number_input("Amount", min_value=0.0)
    category = st.text_input("Category")

    if st.button("Add"):
        response = requests.post(
            f"{API}/expenses",
            json={"title": title,
                  "amount": amount,
                  "category": category}
        )
        if response.status_code == 200:
            st.success("Expense added successfully!")
        else:
            st.error("Failed to add expense.")

elif page == "Manage Expenses":
    st.header("Manage Expenses")
    data = requests.get(f"{API}/expenses").json()

    if not data:
        st.write("No expenses found.")
    else:
        # Display expenses list
        st.subheader("Expense List")
        for e in data:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"**{e['title']}** - {e['category']} - ${e['amount']}")
            with col2:
                if st.button(f"Delete {e['id']}", key=f"delete_{e['id']}"):
                    response = requests.delete(f"{API}/expenses/{e['id']}")
                    if response.status_code == 200:
                        st.success(f"Expense {e['id']} deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to delete expense.")

        # Add chart
        st.subheader("Expense Breakdown by Category")
        df = pd.DataFrame(data)
        if not df.empty:
            category_totals = df.groupby('category')['amount'].sum().reset_index()
            st.bar_chart(category_totals.set_index('category'))
        else:
            st.write("No data to display in chart.")
