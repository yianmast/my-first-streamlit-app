# ==========================================
# 6. SAVINGS & INVESTMENT FORECAST
# ==========================================

import altair as alt

st.divider()

st.header("📈 6. Your 12-Month Financial Forecast")

st.write(
    "See how your savings and investments could grow "
    "over the next 12 months."
)

# ------------------------------------------
# ACCOUNT INFORMATION
# ------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("🏦 Savings Account")

    current_savings = st.number_input(
        "Current Savings Balance ($)",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )

    savings_apy = st.number_input(
        "Savings APY (%)",
        min_value=0.0,
        max_value=100.0,
        value=4.0,
        step=0.1
    )

    st.info(
        f"Monthly savings contribution: "
        f"${savings_amount:,.2f}"
    )


with col2:

    st.subheader("📈 Investment Account")

    current_investments = st.number_input(
        "Current Investment Balance ($)",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )

    investment_return = st.number_input(
        "Expected Annual Investment Return (%)",
        min_value=-100.0,
        max_value=100.0,
        value=7.0,
        step=0.5
    )

    st.info(
        f"Monthly investment contribution: "
        f"${investment_amount:,.2f}"
    )


# ------------------------------------------
# MONTHLY GROWTH CALCULATIONS
# ------------------------------------------

# Convert effective annual rates to monthly rates

monthly_savings_rate = (
    (1 + savings_apy / 100) ** (1 / 12) - 1
)

monthly_investment_rate = (
    (1 + investment_return / 100) ** (1 / 12) - 1
)

savings_balance = current_savings
investment_balance = current_investments

forecast_data = []

# Month 0 = current balances

forecast_data.append({
    "Month": 0,
    "Savings": savings_balance,
    "Investments": investment_balance,
    "Combined": savings_balance + investment_balance
})

# Forecast the next 12 months

for month in range(1, 13):

    # Apply monthly growth
    savings_balance *= (1 + monthly_savings_rate)

    investment_balance *= (1 + monthly_investment_rate)

    # Add monthly contributions
    savings_balance += savings_amount

    investment_balance += investment_amount

    forecast_data.append({
        "Month": month,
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
    id_vars="Month",
    value_vars=["Savings", "Investments", "Combined"],
    var_name="Account",
    value_name="Balance"
)

chart = (
    alt.Chart(chart_df)
    .mark_line(point=True, strokeWidth=3)
    .encode(
        x=alt.X(
            "Month:Q",
            title="Month",
            scale=alt.Scale(domain=[0, 12]),
            axis=alt.Axis(tickMinStep=1)
        ),
        y=alt.Y(
            "Balance:Q",
            title="Projected Balance ($)",
            axis=alt.Axis(format="$,.0f")
        ),
        color=alt.Color(
            "Account:N",
            title="Account",
            scale=alt.Scale(
                domain=["Savings", "Investments", "Combined"],
                range=["#16A34A", "#2563EB", "#9333EA"]
            )
        ),
        tooltip=[
            alt.Tooltip("Month:Q", title="Month"),
            alt.Tooltip("Account:N", title="Account"),
            alt.Tooltip(
                "Balance:Q",
                title="Projected Balance",
                format="$,.2f"
            )
        ]
    )
    .properties(height=400)
    .interactive()
)

st.altair_chart(chart, use_container_width=True)


# ------------------------------------------
# FORECAST SUMMARY
# ------------------------------------------

st.subheader("🎯 Your Projected Results After 12 Months")

final_savings = forecast_df.iloc[-1]["Savings"]
final_investments = forecast_df.iloc[-1]["Investments"]

final_combined = final_savings + final_investments

total_starting_balance = (
    current_savings + current_investments
)

total_contributions = (
    savings_amount + investment_amount
) * 12

estimated_growth = (
    final_combined
    - total_starting_balance
    - total_contributions
)

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "🏦 Projected Savings",
        f"${final_savings:,.2f}"
    )

with col2:

    st.metric(
        "📈 Projected Investments",
        f"${final_investments:,.2f}"
    )

with col3:

    st.metric(
        "💰 Combined Balance",
        f"${final_combined:,.2f}"
    )


st.metric(
    "✨ Estimated Interest & Investment Growth",
    f"${estimated_growth:,.2f}"
)


# ------------------------------------------
# MONTH-BY-MONTH TABLE
# ------------------------------------------

with st.expander("📋 View Month-by-Month Forecast"):

    display_df = forecast_df.copy()

    display_df["Savings"] = display_df["Savings"].map(
        "${:,.2f}".format
    )

    display_df["Investments"] = display_df["Investments"].map(
        "${:,.2f}".format
    )

    display_df["Combined"] = display_df["Combined"].map(
        "${:,.2f}".format
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )


st.caption(
    "Forecast assumes constant annual rates, monthly "
    "compounding, and contributions at the end of each month. "
    "Actual investment returns will vary. Taxes, fees, and "
    "withdrawals are not included."
)
