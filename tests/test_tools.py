# test_tools.py
# Author: Gia Nguyen

import database
from tools import SummitWealthTools


def make_tools(tmp_path):
    """Build tools over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return SummitWealthTools(db_file)


def customer(text):
    """Build a history that holds one customer message."""
    return [{"role": "user", "content": text}]


def test_lookup_finds_plan_id_inside_sentence(tmp_path):
    tools = make_tools(tmp_path)

    text = "Can you tell me about plan P100?"

    reply = tools.run(
        "look_up_plan",
        {"plan_id": text},
        customer(text),
    )

    assert "P100" in reply
    assert "$300.00" in reply


def test_lookup_finds_fund_inside_sentence(tmp_path):
    tools = make_tools(tmp_path)

    text = "Can you tell me about VOO?"

    reply = tools.run(
        "look_up_fund",
        {"ticker": text},
        customer(text),
    )

    assert "Vanguard S&P 500 ETF" in reply


def test_contribution_change_waits(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "request_contribution_change",
        {"plan_id": "P100", "new_value": "500"},
        customer("Change my plan P100 contribution to 500"),
    )

    assert "Request 1 was sent to staff" in reply

    request = database.find_request(tools.db_file, 1)
    assert request["status"] == "waiting"

    plan = database.find_retirement_plan(tools.db_file, "P100")
    assert plan["monthly_contribution"] == 300.0


def test_unknown_tool_is_refused(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "delete_plan",
        {},
        customer("Delete my retirement plan"),
    )

    assert "There is no tool named" in reply


def test_missing_plan_id_is_refused(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "look_up_plan",
        {},
        customer("Where is my retirement plan?"),
    )

    assert "plan ID is missing" in reply


def test_made_up_plan_id_is_refused(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "look_up_plan",
        {"plan_id": "P101"},
        customer("Tell me about P100"),
    )

    assert "has not given that plan ID" in reply


def test_made_up_contribution_is_refused(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "request_contribution_change",
        {"plan_id": "P100", "new_value": "900"},
        customer("Change P100 contribution to 500"),
    )

    assert "has not given that contribution" in reply
    assert database.waiting_requests(tools.db_file) == []


def test_check_request_reports_waiting(tmp_path):
    tools = make_tools(tmp_path)

    database.add_change_request(tools.db_file, "P100", "500")

    reply = tools.run(
        "check_request",
        {"number": "1"},
        customer("What is the status of request 1?"),
    )

    assert "waiting for staff" in reply
