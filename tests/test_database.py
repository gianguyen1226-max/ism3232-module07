# test_database.py
# Author: Gia Nguyen

import database


def make_db(tmp_path):
    """Create a fresh database for each test."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return db_file


def test_create_tables_twice_adds_no_duplicate_rows(tmp_path):
    db_file = make_db(tmp_path)
    database.create_tables(db_file)

    assert len(database.all_retirement_plans(db_file)) == 5
    assert len(database.list_funds(db_file)) == 5


def test_find_retirement_plan_needs_the_exact_id(tmp_path):
    db_file = make_db(tmp_path)

    assert database.find_retirement_plan(db_file, "P100") is not None
    assert database.find_retirement_plan(db_file, "P10") is None
    assert database.find_retirement_plan(db_file, "P999") is None


def test_sql_in_a_plan_id_is_just_text(tmp_path):
    db_file = make_db(tmp_path)

    assert database.find_retirement_plan(db_file, "P100' OR '1'='1") is None


def test_change_requests_get_numbers_and_wait(tmp_path):
    db_file = make_db(tmp_path)

    first = database.add_change_request(db_file, "P100", "500")
    second = database.add_change_request(db_file, "P101", "600")

    assert first == 1
    assert second == 2
    assert database.find_request(db_file, first)["status"] == "waiting"
    assert database.find_request(db_file, second)["status"] == "waiting"
    assert len(database.waiting_requests(db_file)) == 2
    assert (
        database.find_retirement_plan(db_file, "P100")["monthly_contribution"] == 300.0
    )


def test_approve_changes_the_contribution_once(tmp_path):
    db_file = make_db(tmp_path)

    database.add_change_request(db_file, "P100", "500")
    database.approve_request(db_file, 1)

    assert (
        database.find_retirement_plan(db_file, "P100")["monthly_contribution"] == 500.0
    )

    assert database.find_request(db_file, 1)["status"] == "approved"

    database.approve_request(db_file, 1)

    assert (
        database.find_retirement_plan(db_file, "P100")["monthly_contribution"] == 500.0
    )

    assert database.waiting_requests(db_file) == []


def test_reject_changes_nothing_and_cannot_be_approved_later(tmp_path):
    db_file = make_db(tmp_path)

    database.add_change_request(db_file, "P100", "500")
    database.reject_request(db_file, 1)

    assert database.find_request(db_file, 1)["status"] == "rejected"

    database.approve_request(db_file, 1)

    assert (
        database.find_retirement_plan(db_file, "P100")["monthly_contribution"] == 300.0
    )

    assert database.find_request(db_file, 1)["status"] == "rejected"
    assert database.waiting_requests(db_file) == []
