from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio

from dotenv import load_dotenv
load_dotenv()

class Patient(BaseModel):
    name: str
    level: str


patientOne = Patient(
    name= "Elen",
    level= "Patient"
)

async def dynamic_instructions(ctx: RunContextWrapper[Patient], agent: Agent):
    if ctx.context.level == "Patient":
        return """
            Use simple, non-technical language. Explain medical terms in everyday words.
            Be empathetic and reassuring.
"""

    elif ctx.context.level == "Medical Student":
        return """
            Use moderate medical terminology with explanations. Include learning opportunities.
"""

    elif ctx.context.level == "Doctor":
        return """
            Use full medical terminology, abbreviations, and clinical language.
            Be concise and professional.
"""

medical_agent = Agent(
    name= "Medical Agent",
    instructions= dynamic_instructions
)

async def main():
    with trace("Medical Dynamic Instructions"):
        result = await Runner.run(
            medical_agent,
            "what is flu",
            run_config=config,
            context=patientOne
        )

        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())