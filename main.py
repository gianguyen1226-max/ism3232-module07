# main.py
# Author: Gia Nguyen

from agent import SupportChatbot
from database import (
    all_retirement_plans,
    approve_request,
    create_tables,
    reject_request,
    waiting_requests,
)
from ollama_model import OllamaModel
from settings import DB_FILE, INSTRUCTIONS, MODEL_NAME
from tools import SummitWealthTools

create_tables(DB_FILE)

bot = SupportChatbot(
    "Summit",
    INSTRUCTIONS,
    SummitWealthTools(DB_FILE),
    OllamaModel(MODEL_NAME),
)

print("Welcome to Summit Wealth Management!")
print("Type a message, or type quit to stop.")

user_message = input("You: ")

while user_message != "quit":
    print(f"{bot.name}: {bot.respond(user_message)}")
    user_message = input("You: ")

print(f"Messages in this conversation: {len(bot.history)}")

print("Staff review")

for request in waiting_requests(DB_FILE):
    number = request["number"]

    print(
        f"Request {number}: {request['plan_id']} "
        f"to ${float(request['new_value']):.2f} per month"
    )

    answer = input("Approve? yes or no: ")

    if answer == "yes":
        approve_request(DB_FILE, number)
        print(f"Request {number} approved.")
    elif answer == "no":
        reject_request(DB_FILE, number)
        print(f"Request {number} rejected.")
    else:
        print(f"Request {number} is still waiting.")

print("Retirement Plans")

for plan in all_retirement_plans(DB_FILE):
    print(
        plan["plan_id"],
        plan["client_name"],
        f"${plan['monthly_contribution']:.2f} per month",
    )
