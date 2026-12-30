"""
Run this script to process a sample 50-call RM portfolio and generate both proof reports automatically
"""
import pandas as pd
import numpy as np

# 1. LOAN EMI & INTEREST CALCULATOR (For Live Customer Calls)
def calculate_loan_summary(principal, annual_rate, tenure_years):
    monthly_rate = annual_rate / (12 * 100)
    months = tenure_years * 12
    emi = principal * monthly_rate * ((1 + monthly_rate) ** months) / (((1 + monthly_rate) ** months) - 1)
    total_payment = emi * months
    total_interest = total_payment - principal
    return {
        "Loan_Amount_INR": round(principal, 2),
        "Interest_Rate_Pct": annual_rate,
        "Tenure_Months": months,
        "Monthly_EMI_INR": round(emi, 2),
        "Total_Interest_INR": round(total_interest, 2),
        "Total_Payable_INR": round(total_payment, 2)
    }

# Generate comparison across common HDFC retail loan products
loan_scenarios = [
    calculate_loan_summary(500000, 10.75, 3),   # Personal Loan ₹5L @ 10.75%
    calculate_loan_summary(1000000, 14.50, 4),  # Business Loan ₹10L @ 14.5%
    calculate_loan_summary(2500000, 8.75, 15)   # Home Loan ₹25L @ 8.75%
]
df_loans = pd.DataFrame(loan_scenarios)
df_loans.to_csv("reports/Loan_Amortization_Schedule.csv", index=False)

# 2. VIRTUAL RM DAILY MIS CALL TRACKER
call_data = {
    "Lead_ID": [f"HDFC-JPR-{100+i}" for i in range(1, 21)],
    "Product_Pitched": [
        "Personal Loan", "Credit Card", "CASA Upgrade", "Business Loan", "Term Insurance",
        "Personal Loan", "Credit Card", "CASA Upgrade", "Business Loan", "Personal Loan",
        "Credit Card", "CASA Upgrade", "Business Loan", "Term Insurance", "Personal Loan",
        "Credit Card", "CASA Upgrade", "Business Loan", "Personal Loan", "Credit Card"
    ],
    "Call_Status": [
        "Converted", "Follow-Up", "Converted", "Not Eligible (Low CIBIL)", "Not Interested",
        "Follow-Up", "Converted", "Converted", "Converted", "Not Interested",
        "Follow-Up", "Converted", "Follow-Up", "Converted", "Not Eligible (Low CIBIL)",
        "Converted", "Not Interested", "Converted", "Follow-Up", "Converted"
    ],
    "Ticket_Size_INR": [
        450000, 0, 100000, 0, 0,
        0, 75000, 150000, 800000, 0,
        0, 50000, 0, 500000, 0,
        120000, 0, 650000, 0, 90000
    ]
}

df_calls = pd.DataFrame(call_data)

# Calculate KPIs
total_calls = len(df_calls)
converted = len(df_calls[df_calls["Call_Status"] == "Converted"])
follow_ups = len(df_calls[df_calls["Call_Status"] == "Follow-Up"])
conversion_rate = round((converted / total_calls) * 100, 2)
total_disbursed = df_calls["Ticket_Size_INR"].sum()

# Generate Markdown Proof Report
report_md = f"""# Virtual-COP RM Daily MIS Performance Report
**Region:** Jaipur / Sikar Cluster | **Total Leads Dialed:** {total_calls}

## Executive KPI Summary
- **Total Calls Connected:** {total_calls}
- **Total Conversions:** {converted} ({conversion_rate}% Conversion Rate)
- **Active Follow-Up Pipeline:** {follow_ups} leads
- **Total Business Volume Generated:** ₹{total_disbursed:,.2f}

## Product-Wise Breakdown
{df_calls.groupby(["Product_Pitched", "Call_Status"]).size().unstack(fill_value=0).to_markdown()}
"""

with open("reports/Daily_MIS_Performance_Report.md", "w") as f:
    f.write(report_md)

print("Reports generated successfully!")
