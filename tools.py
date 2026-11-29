# tools.py
# Author: Gia Nguyen

import database


class SummitWealthTools:
    """The tools the model may ask for. Every request is checked in run first."""

    def __init__(self, db_file):
        """Remember which database the tools read and write."""
        self.db_file = db_file

    def tool_list(self):
        """Return the tools the model may ask for."""
        return [
            self.look_up_plan,
            self.look_up_fund,
            self.list_funds,
            self.request_contribution_change,
            self.check_request,
        ]

    def look_up_plan(self, plan_id):
        """Look up information about a retirement plan.

        Args:
            plan_id: The retirement plan ID, like P100.
        """
        for word in plan_id.upper().split():
            plan = database.find_retirement_plan(self.db_file, word.strip("?.!,"))
            if plan is not None:
                return (
                    f"Plan {plan['plan_id']} has a retirement age of "
                    f"{plan['retirement_age']}, a monthly contribution of "
                    f"${plan['monthly_contribution']:.2f}, "
                    f"and invests in {plan['fund_ticker']}."
                )
        return "No retirement plan with that ID was found. Plan IDs look like P100."

    def look_up_fund(self, ticker):
        """Look up information about an investment fund.

        Args:
            ticker: The investment fund ticker, like VOO.
        """
        for word in ticker.upper().split():
            fund = database.find_fund(self.db_file, word.strip("?.!,"))
            if fund is not None:
                return (
                    f"{fund['ticker']} is {fund['fund_name']}. "
                    f"Category: {fund['category']}. "
                    f"Volatility: {fund['volatility']}."
                )
        return "That investment fund was not found."

    def list_funds(self):
        """List the available investment funds.

        Args:
            None.
        """
        funds = database.list_funds(self.db_file)
        names = []
        for fund in funds:
            names.append(f"{fund['ticker']}: {fund['fund_name']}")
        return "\n".join(names)

    def request_contribution_change(self, plan_id, new_value):
        """Ask staff to change a monthly retirement contribution.

        Args:
            plan_id: The retirement plan ID, like P100.
            new_value: The new monthly contribution, like 500.
        """
        plan_id = plan_id.upper()

        if database.find_retirement_plan(self.db_file, plan_id) is None:
            return "No retirement plan with that ID was found."

        try:
            amount = float(new_value)
        except ValueError:
            return "Please enter a valid monthly contribution."

        if not 0 <= amount < float("inf"):
            return "Please enter a valid nonnegative monthly contribution."

        number = database.add_change_request(self.db_file, plan_id, new_value)

        return (
            f"Request {number} was sent to staff. "
            "The monthly contribution has not changed yet."
        )

    def check_request(self, number):
        """Check what staff decided about one contribution change request.

        Args:
            number: The request number, like 3.
        """
        try:
            request = database.find_request(self.db_file, int(number))
        except ValueError:
            return "Request numbers look like 3."
        except OverflowError:
            return f"There is no request {number}."

        if request is None:
            return f"There is no request {number}."

        plan_id = request["plan_id"]

        if request["status"] == "waiting":
            return f"Request {number} for plan {plan_id} is waiting for staff."

        return f"Request {number} for plan {plan_id} was {request['status']}."

    def run(self, name, arguments, history):
        """Check one tool request. Run the tool only if every check passes."""

        if name == "look_up_plan":
            plan_id = self.clean(arguments, "plan_id")

            if plan_id == "":
                return "The plan ID is missing. Ask the customer for it."

            if not self.customer_said(history, plan_id):
                return "The customer has not given that plan ID. Ask them for it."

            return self.look_up_plan(plan_id)

        if name == "look_up_fund":
            ticker = self.clean(arguments, "ticker")

            if ticker == "":
                return "The fund ticker is missing. Ask the customer for it."

            if not self.customer_said(history, ticker):
                return "The customer has not given that fund ticker."

            return self.look_up_fund(ticker)

        if name == "list_funds":
            return self.list_funds()

        if name == "request_contribution_change":
            plan_id = self.clean(arguments, "plan_id")
            new_value = self.clean(arguments, "new_value")

            if plan_id == "" or new_value == "":
                return "The plan ID and new contribution are both needed."

            if not self.customer_said(history, plan_id):
                return "The customer has not given that plan ID. Ask them for it."

            if not self.customer_said(history, new_value):
                return "The customer has not given that contribution."

            return self.request_contribution_change(plan_id, new_value)

        if name == "check_request":
            number = self.clean(arguments, "number")

            if number == "":
                return "The request number is missing. Ask the customer for it."

            if not self.customer_said(history, number):
                return (
                    "The customer has not given that request number. Ask them for it."
                )

            return self.check_request(number)

        return f"There is no tool named {name}."

    def clean(self, arguments, key):
        """Return one argument as text without extra spaces, or "" if it is missing."""
        return str(arguments.get(key, "")).strip()

    def words(self, text):
        """Return text in lower case as whole words, without ?.!,# around each word."""
        cleaned = []
        for word in text.lower().split():
            cleaned.append(word.strip("?.!,#"))
        return " " + " ".join(cleaned) + " "

    def customer_said(self, history, text):
        """Return True if the customer typed text as whole words."""
        wanted = self.words(text)
        for message in history:
            if message["role"] == "user" and wanted in self.words(message["content"]):
                return True
        return False
