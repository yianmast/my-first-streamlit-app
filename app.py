import streamlit as st
import pandas as pd

# -----------------------------
# PAGE SETTINGS
# -----------------------------

st.set_page_config(
    page_title="Smart Budget Planner",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Smart Budget Planner")

st.write(
    "Track your income, manage expenses, "
    "and plan your savings and investments."
)

# -----------------------------
# SESSION STATE
# -----------------------------

# Keep expenses saved when Streamlit reruns

if "expenses" not in st.session_state:
    st.session_state.expenses = []


# -----------------------------
# 1. INCOME
# -----------------------------

st.header("💵 1. Your Income")

income = st.number_input(
    "How much do you earn per paycheck?",
    min_value=0.0,
    value=2500.0,
    step=100.0
)

frequency = st.selectbox(
    "How often do you get paid?",
    [
        "Monthly",
        "Semi-monthly (twice per month)",
        "Biweekly (every 2 weeks)"
    ]
)

# Convert income to monthly

if frequency == "Monthly":
    monthly_income = income

elif frequency == "Semi-monthly (twice per month)":
    monthly_income = income * 2

else:
    monthly_income = income * 26 / 12

st.metric(
    "Estimated Monthly Income",
    f"${monthly_income:,.2f}"
)

st.divider()


# -----------------------------
# 2. EXPENSES
# -----------------------------

st.header("🧾 2. Your Expenses")

st.write("Add your monthly expenses below.")

with st.form("expense_form", clear_on_submit=True):

    expense_name = st.text_input(
        "Expense Name",
        placeholder="Example: Rent"
    )

    expense_cost = st.number_input(
        "Monthly Cost ($)",
        min_value=0.0,
        step=10.0
    )

    add_expense = st.form_submit_button(
        "➕ Add Expense"
    )

    if add_expense:

        if expense_name.strip() and expense_cost > 0:

            st.session_state.expenses.append({
                "Expense": expense_name.strip(),
                "Cost": expense_cost
            })

            st.success("Expense added!")

        else:
            st.warning(
                "Enter an expense name and a cost greater than zero."
            )


# -----------------------------
# EXPENSE LIST
# -----------------------------

if st.session_state.expenses:

    st.subheader("Your Expense List")

    total_expenses = sum(
        item["Cost"]
        for item in st.session_state.expenses
    )

    # Display each expense

    for index, item in enumerate(
        st.session_state.expenses
    ):

        col1, col2, col3, col4 = st.columns(
            [3, 2, 2, 1]
        )

        with col1:
            st.write(item["Expense"])

        with col2:
            st.write(f"${item['Cost']:,.2f}")

        with col3:

            if monthly_income > 0:
                percentage = (
                    item["Cost"] / monthly_income
                ) * 100
            else:
                percentage = 0

            st.write(f"{percentage:.1f}% of income")

        with col4:

            if st.button(
                "🗑️",
                key=f"delete_{index}"
            ):

                st.session_state.expenses.pop(index)
                st.rerun()

    st.metric(
        "Total Monthly Expenses",
        f"${total_expenses:,.2f}"
    )

    if monthly_income > 0:

        expense_percentage = (
            total_expenses / monthly_income
        ) * 100

    else:
        expense_percentage = 0

    st.write(
        f"Your expenses use "
        f"**{expense_percentage:.1f}%** "
        f"of your monthly income."
    )

    # Expense chart

    df = pd.DataFrame(
        st.session_state.expenses
    )

    chart_data = df.groupby(
        "Expense",
        as_index=False
    )["Cost"].sum()

    st.subheader("Expense Breakdown")

    st.bar_chart(
        chart_data.set_index("Expense")
    )

else:

    total_expenses = 0

    st.info("No expenses added yet.")


st.divider()


# -----------------------------
# 3. REMAINING MONEY
# -----------------------------

st.header("💵 3. Money Available")

remaining = monthly_income - total_expenses

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Monthly Income",
        f"${monthly_income:,.2f}"
    )

with col2:

    st.metric(
        "Monthly Expenses",
        f"${total_expenses:,.2f}"
    )

with col3:

    st.metric(
        "Money Remaining",
        f"${remaining:,.2f}"
    )


if remaining < 0:

    st.error(
        "⚠️ Your expenses are higher than your income!"
    )

elif remaining == 0:

    st.warning(
        "You have no money remaining this month."
    )

else:

    st.success(
        "You have money available to allocate!"
    )


st.divider()


# -----------------------------
# 4. SAVINGS AND INVESTMENTS
# -----------------------------

st.header("🏦 4. Plan Your Money")

st.write(
    "Choose how much of your remaining money "
    "you want to save and invest."
)

st.info(
    "Suggested starting point: "
    "5% savings and 5% investments."
)

# Savings slider

savings_percent = st.slider(
    "Savings Allocation (%)",
    min_value=0,
    max_value=100,
    value=5,
    step=1
)

# Investment slider
# Prevent combined allocation above 100%

investment_percent = st.slider(
    "Investment Allocation (%)",
    min_value=0,
    max_value=100 - savings_percent,
    value=min(5, 100 - savings_percent),
    step=1
)

fun_percent = (
    100 - savings_percent - investment_percent
)

# Calculate allocations only from positive money

available_money = max(remaining, 0)

savings_amount = (
    available_money * savings_percent / 100
)

investment_amount = (
    available_money * investment_percent / 100
)

fun_amount = (
    available_money * fun_percent / 100
)


# -----------------------------
# 5. BUDGET RESULTS
# -----------------------------

st.header("🎯 5. Your Budget Plan")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        f"🏦 Savings ({savings_percent}%)",
        f"${savings_amount:,.2f}"
    )

with col2:

    st.metric(
        f"📈 Investments ({investment_percent}%)",
        f"${investment_amount:,.2f}"
    )

with col3:

    st.metric(
        f"🎉 Fun Money ({fun_percent}%)",
        f"${fun_amount:,.2f}"
    )


# -----------------------------
# BUDGET CHART
# -----------------------------

if available_money > 0:

    budget_df = pd.DataFrame({
        "Category": [
            "Savings",
            "Investments",
            "Fun Money"
        ],
        "Amount": [
            savings_amount,
            investment_amount,
            fun_amount
        ]
    })

    st.subheader("Your Money Allocation")

    st.bar_chart(
        budget_df.set_index("Category")
    )


# -----------------------------
# FINAL SUMMARY
# -----------------------------

st.divider()

st.header("📋 Monthly Budget Summary")

summary = pd.DataFrame({
    "Category": [
        "Income",
        "Expenses",
        "Savings",
        "Investments",
        "Fun Money"
    ],
    "Amount ($)": [
        monthly_income,
        total_expenses,
        savings_amount,
        investment_amount,
        fun_amount
    ]
})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "This calculator is for budgeting purposes. "
    "Income is assumed to be take-home pay. "
    "All expenses and allocations are monthly."
)
