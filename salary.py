import streamlit as st

# Title
st.title("💼 Employee Salary Calculator")

# Employee Name
name = st.text_input("Enter Employee Name")

# Basic Salary
basic_salary = st.number_input(
    "Enter Basic Salary (₹)",
    min_value=0.0,
    value=20000.0,
    step=1000.0
)

# HRA Percentage
hra_percent = st.slider(
    "Select HRA Percentage (%)",
    min_value=0,
    max_value=50,
    value=20
)

# DA Percentage
da_percent = st.slider(
    "Select DA Percentage (%)",
    min_value=0,
    max_value=50,
    value=10
)

# Tax Percentage
tax_percent = st.slider(
    "Select Tax Percentage (%)",
    min_value=0,
    max_value=30,
    value=5
)

# Calculate Button
if st.button("Calculate Salary"):

    hra = (hra_percent / 100) * basic_salary
    da = (da_percent / 100) * basic_salary

    gross_salary = basic_salary + hra + da

    tax = (tax_percent / 100) * gross_salary

    net_salary = gross_salary - tax

    st.write("## Salary Details")
    st.write("Employee Name:", name)
    st.write("Basic Salary: ₹", basic_salary)
    st.write("HRA: ₹", hra)
    st.write("DA: ₹", da)
    st.write("Gross Salary: ₹", gross_salary)
    st.write("Tax Deduction: ₹", tax)
    st.write("### Net Salary: ₹", net_salary)