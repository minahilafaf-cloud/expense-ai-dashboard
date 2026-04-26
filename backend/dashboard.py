import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# Database connect
conn = sqlite3.connect("database/expenses.db")

st.title("💸 Personal Expense Analytics Dashboard")

# Fetch data
df = pd.read_sql_query("SELECT * FROM expenses", conn)

# Total Expense
total_expense = df['amount'].sum()
st.subheader(f"Total Expense: Rs. {total_expense}")

# Category-wise expense
category_sum = df.groupby('category')['amount'].sum().reset_index()
st.subheader("Category-wise Expense")
st.dataframe(category_sum)

# Pie Chart
fig = px.pie(category_sum, names='category', values='amount', title="Expense by Category")
st.plotly_chart(fig)

# Bar Chart
fig2 = px.bar(category_sum, x='category', y='amount', title="Category-wise Expense Bar Chart", color='category')
st.plotly_chart(fig2)