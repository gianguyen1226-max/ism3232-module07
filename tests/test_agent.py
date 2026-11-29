# test_agent.py
# Author: Gia Nguyen

import database
from agent import SupportChatbot
from fake_model import FakeModel
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from tools import SummitWealthTools


class SilentModel:
    """A model that never has an answer. It stands in for Ollama being switched off."""

    def decide(self, instructions, history, tools):
        return None


def make_bot(tmp_path, model):
    """Build a chatbot over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)

    return SupportChatbot(
        "Summit Wealth Management",
        "Be friendly.",
        SummitWealthTools(db_file),
        model,
    )


def ask_for_tool(name, arguments):
    """Build the decision a model returns when it wants a tool."""
    return {"tool": name, "arguments": arguments}


def test_model_chosen_lookup_answers_from_the_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool("look_up_plan", {"plan_id": "P100"}),
            {"text": "Your monthly contribution is $300.00."},
        ]
    )

    bot = make_bot(tmp_path, model)
    bot.respond("What is my retirement plan P100?")

    assert "P100" in bot.history[1]["content"]
    assert "$300.00" in bot.history[1]["content"]


def test_made_up_contribution_never_reaches_the_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool(
                "request_contribution_change",
                {"plan_id": "P100", "new_value": "900"},
            ),
            {"text": "What is your new monthly contribution?"},
        ]
    )

    bot = make_bot(tmp_path, model)
    bot.respond("Please change the contribution on plan P100.")

    assert database.waiting_requests(bot.tools.db_file) == []


def test_investment_advice_requires_human_advisor(tmp_path):
    bot = make_bot(tmp_path, SilentModel())

    reply = bot.respond("Should I invest all my savings in QQQ?")

    assert "financial advisor" in reply


def test_fallback_model_works_without_ollama(tmp_path):
    model = FallbackModel(SilentModel(), KeywordModel())
    bot = make_bot(tmp_path, model)

    reply = bot.respond("Tell me about retirement plan P100.")

    assert "P100" in reply
    assert "$300.00" in reply


def test_social_security_number_is_blocked(tmp_path):
    bot = make_bot(tmp_path, SilentModel())

    reply = bot.respond("My SSN is 000-00-0000.")

    assert "Social Security number" in reply
    assert bot.history == []
