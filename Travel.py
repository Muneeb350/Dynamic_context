from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio

from dotenv import load_dotenv
load_dotenv()


class Traveler(BaseModel):
    trip_type: str
    traveler_profile: str


traveler_one = Traveler(
    trip_type= "Adventure",
    traveler_profile= "Solo"
)

async def dynamic_instructions(ctx: RunContextWrapper[Traveler], agent: Agent):
    if ctx.context.trip_type == "Adventure" and ctx.context.traveler_profile == "Solo":
        return """
            Suggest exciting activities, focus on safety tips,
            recommend social hostels and group tours for meeting people.
"""

    elif ctx.context.trip_type == "Cultural" and ctx.context.traveler_profile == "Family":
        return """
            Focus on educational attractions, kid-friendly museums,
            interactive experiences, family accommodations.
"""

    elif ctx.context.trip_type == "Business" and ctx.context.traveler_profile == "Executive":
        return """
            Emphasize efficiency, airport proximity, business centers, reliable wifi,
            premium lounges.
"""


traveler_agent = Agent(
    name= "Traveler Agent",
    instructions= dynamic_instructions
)


async def main():
    with trace ("Traveler Dynamic Instructions"):
        result = await Runner.run (
            traveler_agent,
            "I'm planning a trip, what should I do there?",
            run_config= config,
            context= traveler_one
        )

        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())