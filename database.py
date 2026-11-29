# database.py
# Author: Gia Nguyen

import sqlite3


def query_all(db_file, sql, values=()):
    """Run a SELECT and return every row as a dictionary."""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, values).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def query_one(db_file, sql, values=()):
    """Run a SELECT and return the first row as a dictionary, or None."""
    rows = query_all(db_file, sql, values)
    if rows == []:
        return None
    return rows[0]


def change(db_file, sql, values=()):
    """Run an INSERT or UPDATE, save it, and return the ID of the last row inserted."""
    conn = sqlite3.connect(db_file)
    cursor = conn.execute(sql, values)
    conn.commit()
    row_id = cursor.lastrowid
    conn.close()
    return row_id


def create_tables(db_file):
    """Create the tables and the sample rows, unless they are already there."""
    with open("schema.sql") as f:
        script = f.read()
    conn = sqlite3.connect(db_file)
    conn.executescript(script)
    conn.commit()
    conn.close()


def find_retirement_plan(db_file, plan_id):
    """Return one retirement plan, or None if it does not exist."""
    return query_one(
        db_file,
        "SELECT * FROM retirement_plans WHERE plan_id = ?",
        (plan_id,),
    )


def find_fund(db_file, ticker):
    """Return one investment fund, or None if it does not exist."""
    return query_one(
        db_file,
        "SELECT * FROM investment_funds WHERE ticker = ?",
        (ticker,),
    )


def list_funds(db_file):
    """Return all available investment funds."""
    return query_all(
        db_file,
        "SELECT * FROM investment_funds",
    )


def add_change_request(db_file, plan_id, new_value):
    """File a request to change a monthly contribution."""
    return change(
        db_file,
        "INSERT INTO change_requests (plan_id, new_value) VALUES (?, ?)",
        (plan_id, new_value),
    )


def find_request(db_file, number):
    """Return one change request, or None if it does not exist."""
    return query_one(
        db_file,
        "SELECT * FROM change_requests WHERE number = ?",
        (number,),
    )


def waiting_requests(db_file):
    """Return all requests waiting for staff approval."""
    return query_all(
        db_file,
        "SELECT * FROM change_requests WHERE status = ?",
        ("waiting",),
    )


def approve_request(db_file, number):
    """Update the monthly contribution and mark the request approved."""
    request = find_request(db_file, number)

    if request is None or request["status"] != "waiting":
        return

    new_value = float(request["new_value"])

    change(
        db_file,
        "UPDATE retirement_plans SET monthly_contribution = ? WHERE plan_id = ?",
        (new_value, request["plan_id"]),
    )

    change(
        db_file,
        "UPDATE change_requests SET status = ? WHERE number = ?",
        ("approved", number),
    )


def reject_request(db_file, number):
    """Reject a waiting request without changing the retirement plan."""
    change(
        db_file,
        "UPDATE change_requests SET status = ? WHERE number = ? AND status = ?",
        ("rejected", number, "waiting"),
    )


def all_retirement_plans(db_file):
    """Return all retirement plans."""
    return query_all(
        db_file,
        "SELECT * FROM retirement_plans",
    )
