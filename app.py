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

# ==========================================
# 6. LONG-TERM FINANCIAL FORECAST
# ==========================================

import altair as alt

st.divider()

st.header("📈 6. Long-Term Financial Forecast")

st.write(
    "Explore how your savings and investments "
    "could grow over time."
)

# ------------------------------------------
# FORECAST PERIOD
# ------------------------------------------

st.subheader("📅 Forecast Settings")

forecast_years = st.slider(
    "How many years would you like to forecast?",
    min_value=1,
    max_value=40,
    value=10,
    step=1
)

total_months = forecast_years * 12

st.info(
    f"Showing a {forecast_years}-year forecast "
    f"({total_months} months)."
)

st.divider()


# ------------------------------------------
# ACCOUNT INPUTS
# ------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("🏦 Savings Account")

    current_savings = st.number_input(
        "Current Savings Balance ($)",
        min_value=0.0,
        value=5000.0,
        step=100.0
    )

    savings_apy = st.number_input(
        "Savings APY (%)",
        min_value=0.0,
        max_value=100.0,
        value=4.0,
        step=0.1
    )

    st.write(
        f"Monthly Contribution: "
        f"**${savings_amount:,.2f}**"
    )


with col2:

    st.subheader("📈 Investment Account")

    current_investments = st.number_input(
        "Current Investment Balance ($)",
        min_value=0.0,
        value=10000.0,
        step=100.0
    )

    investment_return = st.number_input(
        "Expected Annual Investment Return (%)",
        min_value=-100.0,
        max_value=100.0,
        value=7.0,
        step=0.5
    )

    st.write(
        f"Monthly Contribution: "
        f"**${investment_amount:,.2f}**"
    )


# ------------------------------------------
# MONTHLY INTEREST / GROWTH RATES
# ------------------------------------------

# Savings: APY converted to effective monthly rate

monthly_savings_rate = (
    (1 + savings_apy / 100) ** (1 / 12) - 1
)

# Investments: assumed annual return
# converted to equivalent monthly rate

monthly_investment_rate = (
    (1 + investment_return / 100) ** (1 / 12) - 1
)


# ------------------------------------------
# FORECAST CALCULATIONS
# ------------------------------------------

savings_balance = current_savings
investment_balance = current_investments

forecast_data = []

# Starting balances (Year 0)

forecast_data.append({
    "Year": 0,
    "Savings": savings_balance,
    "Investments": investment_balance,
    "Combined": savings_balance + investment_balance
})

# Calculate month-by-month growth

for month in range(1, total_months + 1):

    # Savings interest compounds monthly
    savings_balance *= (1 + monthly_savings_rate)

    # Investment growth applied monthly
    investment_balance *= (1 + monthly_investment_rate)

    # Monthly contributions
    savings_balance += savings_amount
    investment_balance += investment_amount

    # Convert months to years
    current_year = month / 12

    forecast_data.append({
        "Year": current_year,
        "Savings": savings_balance,
        "Investments": investment_balance,
        "Combined": savings_balance + investment_balance
    })


forecast_df = pd.DataFrame(forecast_data)


# ------------------------------------------
# INTERACTIVE LINE CHART
# ------------------------------------------

st.subheader("📊 Projected Account Growth")

chart_df = forecast_df.melt(
    id_vars="Year",
    value_vars=[
        "Savings",
        "Investments",
        "Combined"
    ],
    var_name="Account",
    value_name="Balance"
)

chart = (
    alt.Chart(chart_df)
    .mark_line(
        strokeWidth=3
    )
    .encode(

        x=alt.X(
            "Year:Q",
            title="Years From Today",
            scale=alt.Scale(
                domain=[0, forecast_years]
            )
        ),

        y=alt.Y(
            "Balance:Q",
            title="Projected Balance ($)",
            axis=alt.Axis(
                format="$,.0f"
            )
        ),

        color=alt.Color(
            "Account:N",
            title="Account",
            scale=alt.Scale(
                domain=[
                    "Savings",
                    "Investments",
                    "Combined"
                ],
                range=[
                    "#16A34A",
                    "#2563EB",
                    "#9333EA"
                ]
            )
        ),

        tooltip=[
            alt.Tooltip(
                "Year:Q",
                title="Year",
                format=".1f"
            ),
            alt.Tooltip(
                "Account:N",
                title="Account"
            ),
            alt.Tooltip(
                "Balance:Q",
                title="Balance",
                format="$,.2f"
            )
        ]

    )
    .properties(
        height=450
    )
    .interactive()
)

st.altair_chart(
    chart,
    use_container_width=True
)


# ------------------------------------------
# FINAL RESULTS
# ------------------------------------------

st.subheader(
    f"🎯 Projected Results After {forecast_years} Years"
)

final_savings = savings_balance
final_investments = investment_balance

final_combined = (
    final_savings + final_investments
)

# Total money contributed

total_savings_contributions = (
    savings_amount * total_months
)

total_investment_contributions = (
    investment_amount * total_months
)

total_contributions = (
    total_savings_contributions
    + total_investment_contributions
)

starting_balance = (
    current_savings + current_investments
)

# Growth excluding contributions

total_growth = (
    final_combined
    - starting_balance
    - total_contributions
)


# ------------------------------------------
# SUMMARY METRICS
# ------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "🏦 Savings Balance",
        f"${final_savings:,.2f}"
    )

with col2:

    st.metric(
        "📈 Investment Balance",
        f"${final_investments:,.2f}"
    )

with col3:

    st.metric(
        "💰 Combined Balance",
        f"${final_combined:,.2f}"
    )


st.metric(
    "✨ Estimated Interest & Investment Growth",
    f"${total_growth:,.2f}"
)


# ------------------------------------------
# CONTRIBUTION BREAKDOWN
# ------------------------------------------

st.subheader("💵 Where Your Future Money Comes From")

breakdown_df = pd.DataFrame({
    "Source": [
        "Starting Balance",
        "New Contributions",
        "Interest & Investment Growth"
    ],
    "Amount": [
        starting_balance,
        total_contributions,
        total_growth
    ]
})

st.dataframe(
    breakdown_df,
    use_container_width=True,
    hide_index=True
)


# ------------------------------------------
# YEAR-BY-YEAR TABLE
# ------------------------------------------

st.subheader("📋 Year-by-Year Forecast")

# Select only complete years
yearly_df = forecast_df.iloc[::12].copy()

yearly_df["Year"] = (
    yearly_df["Year"].astype(int)
)

st.dataframe(
    yearly_df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Savings": st.column_config.NumberColumn(
            "Savings",
            format="$%.2f"
        ),
        "Investments": st.column_config.NumberColumn(
            "Investments",
            format="$%.2f"
        ),
        "Combined": st.column_config.NumberColumn(
            "Combined",
            format="$%.2f"
        )
    }
)


# ------------------------------------------
# DISCLAIMER
# ------------------------------------------

st.caption(
    "Forecast assumes constant annual rates, "
    "monthly compounding, and contributions at "
    "the end of each month. Investment returns "
    "are hypothetical and not guaranteed. "
    "Taxes, fees, inflation, and withdrawals "
    "are excluded."
)
