Business Name: Summit Wealth Management

Business Type: Financial Planning and Wealth Management

Description: Summit Wealth Management is a fictional financial services firm that helps clients explore retirement planning and investment education. The application allows clients to calculate hypothetical retirement savings, view general information about index funds and their historical volatility, and request changes to saved retirement plans. Staff members review and approve requests before changes are applied.

## Who uses it

Clients use the chatbot to explore retirement planning,
view investment fund information, and check their saved
retirement plans.

Financial advisors and employees use the Staff tab to
review, approve, or reject requests to change retirement plans.

## Tables

retirement_plans:
plan_id TEXT PRIMARY KEY,
client_name TEXT NOT NULL,
current_age INTEGER NOT NULL,
retirement_age INTEGER NOT NULL,
monthly_contribution REAL NOT NULL,
fund_ticker TEXT NOT NULL

Example row:
('P100', 'Alex Morgan', 25, 65, 300.00, 'VOO')

investment_funds:
ticker TEXT PRIMARY KEY,
fund_name TEXT NOT NULL,
category TEXT NOT NULL,
volatility REAL NOT NULL

Example row:
('VOO', 'Vanguard S&P 500 ETF', 'Large-Cap Stocks', 18.5)

change_requests:
number INTEGER PRIMARY KEY AUTOINCREMENT,
plan_id TEXT NOT NULL,
new_value TEXT NOT NULL,
status TEXT NOT NULL DEFAULT 'waiting'

No sample rows. Requests are created by the chatbot.

 ## Lookup Tools

1. get_retirement_plan(plan_id)
   Looks up a client's saved retirement plan using
   their plan ID.

   Validation: The plan ID must start with "P"
   followed by three numbers, such as P100.
   Invalid IDs are rejected.

   This tool only reads data and never changes it.

2. get_investment_fund(ticker)
   Looks up an investment fund using its ticker symbol.

   Validation: The ticker must be a nonempty string
   containing only letters, such as VOO or QQQ.
   Invalid tickers are rejected.

   Returns the fund's name, category, and sample
   historical volatility information.

   This tool only reads data and never changes it.
   

   ## Change Tool

request_contribution_change(plan_id, new_monthly_contribution)

This tool allows clients to request a change to their monthly
retirement savings contribution.

The tool does not immediately update the retirement plan.
Instead, it creates a new entry in the change_requests table
with a status of "waiting".

Financial advisors use the Staff tab to approve or reject
the request. If approved, the retirement plan is updated.
If rejected, the retirement plan remains unchanged.

## Handoff Rule

If a client asks for personalized investment advice, stock
recommendations, or which investments they should buy or sell,
the chatbot will direct them to a human financial advisor.

This rule runs in Python code before the AI model responds.

The handoff is necessary because investment recommendations
require professional judgment and consideration of each
client's financial situation.

## Sensitive Data

Summit Wealth Management will never collect, store, or
send Social Security numbers (SSNs) to the AI model.

The chatbot will instruct clients not to share their
Social Security numbers.

If a client submits an SSN, the application will prevent
that information from being sent to the AI model.

The application will use fictional client information
for testing and demonstration purposes.

## AI Instructions

You are the AI assistant for Summit Wealth Management,
a fictional financial planning and wealth management firm.

Summit Wealth Management provides retirement planning
education, investment fund information, and hypothetical
retirement savings projections.

Only state facts that appear in these instructions.

Use lookup tools to retrieve saved retirement plans and
investment fund information from the database.

Do not invent investment returns, account balances, or
client information.

Do not provide personalized financial advice, recommend
specific investments, or execute trades.

Refer clients requesting investment advice to a human
financial advisor.

Changes to retirement plans must be approved by staff
before they are applied.

## Five Sample Conversations

1. Retirement Plan Lookup
   Client: What is my retirement plan for P100?
   Chatbot: Uses get_retirement_plan("P100") to retrieve
   the client's saved retirement plan.

2. Investment Fund Lookup
   Client: Can you tell me about VOO?
   Chatbot: Uses get_investment_fund("VOO") to display
   the fund's information and historical volatility.

3. Retirement Contribution Change
   Client: I want to change my monthly contribution
   for plan P101 to $500.
   Chatbot: Files a change request for staff approval.
   The plan is not updated until staff approves it.

4. Human Advisor Handoff
   Client: Should I invest all my savings in QQQ?
   Chatbot: This question requires personalized
   investment advice. Please speak with a financial advisor.

5. Unknown Information
   Client: Does Summit guarantee 15% annual returns?
   Chatbot: I do not have verified information supporting
   that claim. Investment returns are not guaranteed.

   ## Out of Scope

1. The application will not provide personalized financial
   advice or recommend which stocks or funds to buy.

2. The application will not execute real stock trades
   or manage actual investment accounts.

3. The application will not connect to real bank accounts
   or collect sensitive financial information.

4. The application will not use live stock market data.
   Fund information will come from a sample database.

5. The retirement calculator will provide hypothetical
   projections, not guaranteed investment returns.

   ## Capstone Requirements Checklist

- [x] One business with a customer chatbot and Staff tab
- [x] Two business tables plus change_requests
- [x] Two read-only lookup tools with argument validation planned
- [x] One change tool requiring staff approval
- [x] One handoff rule that runs before the AI model
- [x] Sensitive data protection for Social Security numbers
- [x] AI instructions containing required business facts
- [x] Five sample conversations for evaluation

