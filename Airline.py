from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio

from dotenv import load_dotenv
load_dotenv()


class Passenger(BaseModel):
    seat_preference: str
    travel_experience: str

passengerOne = Passenger(
    seat_preference= "Any",
    travel_experience="Premium"
)


async def dynamic_instructions(ctx: RunContextWrapper[Passenger], agent: Agent):
    if ctx.context.seat_preference == "Window" and ctx.context.travel_experience == "First_time":
        return """
            Explain window benefits, mention scenic views, reassure about flight experience
"""

    elif ctx.context.seat_preference == "Middle" and ctx.context.travel_experience == "Frequent":
        return """
            Acknowledge the compromise, suggest strategies, offer alternatives
"""

    elif ctx.context.seat_preference == "Any" and ctx.context.travel_experience == "Premium":
        return """
            Highlight luxury options, upgrades, priority boarding
"""


airline_agent = Agent(
    name= "Airline Agent",
    instructions= dynamic_instructions
)

async def main():
    with trace("Airline Dynamic Instructions"):
        result = await Runner.run(
            airline_agent,
            "I don,t mind any seat, but since I booked premium, what benefits do I get?",
            run_config=config,
            context= passengerOne

        )

        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())