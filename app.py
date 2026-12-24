import streamlit as st

# App title
st.title("💰 My Personal Finance Calculator")

# Introduction
st.write("Welcome to my first Streamlit app!")

st.write("Enter your monthly financial information below.")

# User inputs
income = st.number_input(
    "Monthly Income ($)",
    min_value=0.0,
    value=3000.0
)

expenses = st.number_input(
    "Monthly Expenses ($)",
    min_value=0.0,
    value=2000.0
)

# Calculate button
if st.button("Calculate My Savings"):

    savings = income - expenses

    if income > 0:
        savings_rate = (savings / income) * 100
    else:
        savings_rate = 0

    st.subheader("Your Financial Summary")

    st.metric("Monthly Savings", f"${savings:,.2f}")

    st.metric("Savings Rate", f"{savings_rate:.1f}%")

    if savings > 0:
        st.success("Great job! You're saving money!")

    elif savings == 0:
        st.warning("You're spending exactly what you earn.")

    else:
        st.error("Your expenses exceed your income!")
