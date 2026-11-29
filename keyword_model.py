# keyword_model.py
# Author: Gia Nguyen


class KeywordModel:
    """A stand-in model that decides with keyword rules. It needs no AI."""

    def decide(self, instructions, history, tools):
        """Return a reply or a tool request, based on the last message."""
        last = history[-1]

        if last["role"] == "tool":
            return {"text": last["content"]}

        text = last["content"].lower()

        if "change" in text and "contribution" in text:
            plan_id = ""
            new_value = ""

            for word in text.split():
                word = word.strip("?.!,#")

                if word.startswith("p") and word[1:].isdigit():
                    plan_id = word.upper()

                if word.replace(".", "", 1).isdigit():
                    new_value = word

            return {
                "tool": "request_contribution_change",
                "arguments": {
                    "plan_id": plan_id,
                    "new_value": new_value,
                },
            }

        if "request" in text:
            number = ""

            for word in text.split():
                word = word.strip("?.!,#")
                if word.isdigit():
                    number = word

            return {
                "tool": "check_request",
                "arguments": {"number": number},
            }

        if (
            "plan" in text
            or "p100" in text
            or "p101" in text
            or "p102" in text
            or "p103" in text
            or "p104" in text
        ):
            return {
                "tool": "look_up_plan",
                "arguments": {"plan_id": last["content"]},
            }

        if "list funds" in text or "available funds" in text:
            return {
                "tool": "list_funds",
                "arguments": {},
            }

        if (
            "fund" in text
            or "voo" in text
            or "vti" in text
            or "qqq" in text
            or "bnd" in text
            or "vxus" in text
        ):
            return {
                "tool": "look_up_fund",
                "arguments": {"ticker": last["content"]},
            }

        if "hello" in text:
            return {"text": "Hello! Welcome to Summit Wealth Management."}

        return {
            "text": (
                "I'm not sure how to help with that. "
                "I can look up retirement plans or investment funds."
            )
        }
