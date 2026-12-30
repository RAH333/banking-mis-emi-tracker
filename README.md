Banking MIS & Loan EMI Analytics Engine (banking-mis-emi-tracker)



An automated Python analytics and reporting tool built for Virtual Relationship Managers (Virtual-COP RM) and retail loan officers. It automates two critical daily banking workflows:
1. Real-Time Loan EMI & Amortization Calculation: Computes exact monthly EMIs, total interest payouts, and total payable amounts across Personal Loans, Business Loans, and Home Loans during live customer calls.
2. Daily MIS Performance & Conversion Reporting: Processes raw tele-calling logs to calculate lead conversion rates, active follow-up pipelines, and product-wise sanctioned volumes.

Repository Structure

Show Code

Key Features & Banking Metrics Tracked

• EMI Calculation Engine: Uses standard reducing-balance financial formulas (\(EMI = \frac{P \cdot r \cdot (1+r)^n}{(1+r)^n - 1}\)) to provide transparent repayment comparisons to customers.
• Daily MIS Reporting: Tracks daily dial counts, customer disposition statuses (Converted, Follow-Up, Not Eligible - Low CIBIL, Not Interested), and product mix (Personal Loan, Credit Card, CASA Upgrade, Business Loan, Term Insurance).
• Audit-Ready Outputs: Automatically exports structured Markdown and CSV reports ready for branch manager review.

Sample Output Highlights

• Leads Analyzed: 20 (Jaipur / Sikar Cluster)
• Conversion Rate: 50.0% (10 Converted Leads)
• Total Business Volume Generated: ₹29,85,000

How to Run

1. Clone the repository:bash
git clone https://github.com/<your-username>/banking-mis-emi-tracker.git
cd banking-mis-emi-tracker
Use code with caution.
2. Install dependencies:bash
pip install pandas numpy tabulate
Use code with caution.
3. Run the generator script:bash
python src/mis_and_emi_generator.py
Use code with caution.
4. View generated reports inside the reports/ directory.


# banking-mis-emi-tracker
## Purpose:
Automates two core daily tasks of a Virtual Relationship Manager (RM): calculating accurate loan EMIs/interest schedules for customers on calls, and generating a daily Management Information System (MIS) Conversion Report from raw call logs.

## Tech Stack:
Python (pandas, numpy), CSV datasets, Markdown/Excel report output.

```
banking-mis-emi-tracker/
├── README.md
├── data/
│   └── daily_call_logs.csv
├── src/
│   └── mis_and_emi_generator.py
└── reports/
    ├── Daily_MIS_Performance_Report.md
    └── Loan_Amortization_Schedule.csv
```
