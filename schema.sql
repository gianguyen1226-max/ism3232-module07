-- Summit Wealth Management
-- Retirement Planning Database

CREATE TABLE IF NOT EXISTS retirement_plans (
    plan_id TEXT PRIMARY KEY,
    client_name TEXT NOT NULL,
    current_age INTEGER NOT NULL,
    retirement_age INTEGER NOT NULL,
    monthly_contribution REAL NOT NULL,
    fund_ticker TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS investment_funds (
    ticker TEXT PRIMARY KEY,
    fund_name TEXT NOT NULL,
    category TEXT NOT NULL,
    volatility REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    number INTEGER PRIMARY KEY AUTOINCREMENT,
    plan_id TEXT NOT NULL,
    new_value TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO retirement_plans
(plan_id, client_name, current_age, retirement_age,
 monthly_contribution, fund_ticker)
VALUES
('P100', 'Alex Morgan', 25, 65, 300.00, 'VOO'),
('P101', 'Jordan Lee', 30, 65, 500.00, 'VTI'),
('P102', 'Taylor Smith', 22, 60, 200.00, 'QQQ'),
('P103', 'Casey Brown', 40, 67, 750.00, 'VOO'),
('P104', 'Jamie Wilson', 35, 65, 400.00, 'BND');

INSERT OR IGNORE INTO investment_funds
(ticker, fund_name, category, volatility)
VALUES
('VOO', 'Vanguard S&P 500 ETF', 'Large-Cap Stocks', 18.5),
('VTI', 'Vanguard Total Stock Market ETF', 'Total U.S. Stocks', 19.0),
('QQQ', 'Invesco QQQ Trust', 'Nasdaq-100 Stocks', 25.0),
('BND', 'Vanguard Total Bond Market ETF', 'U.S. Bonds', 6.5),
('VXUS', 'Vanguard Total International Stock ETF', 'International Stocks', 20.0);


