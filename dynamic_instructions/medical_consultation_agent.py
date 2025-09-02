from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich


# 1. Context class
class Person(BaseModel):
    name: str
    user_type: str

# 2 instance
personPatient = Person(name="Ali", user_type="Patient")

personStudent = Person(name="Fatima",user_type="Medical Student")

personDoctor = Person(name="Dr. Ahmed",user_type="Doctor")

# 3. Dynamic Instructions Function
async def medical_dynamic_instructions(ctx: RunContextWrapper[Person], agent: Agent):
    if ctx.context.user_type == "Patient":
        return """
        Use simple, non-technical language.
        Explain medical terms in everyday words.
        Be empathetic and reassuring in tone.
        """
    elif ctx.context.user_type == "Medical Student":
        return """
        Use moderate medical terminology with explanations.
        Include learning opportunities and clear definitions.
        Balance between clinical terms and everyday language.
        """
    elif ctx.context.user_type == "Doctor":
        return """
        Use full medical terminology, abbreviations, and clinical language.
        Be concise, professional, and to the point.
        """

# 4. Define Agent
medical_agent = Agent(
    name="Medical Consultation Agent",
    instructions=medical_dynamic_instructions,
)

# 5. Main function
async def main():
    with trace("Medical Consultation Assistant"):
        result = await Runner.run(
            medical_agent,
            "What is asthma?",
            run_config=config,
            context=personDoctor  # Local context
        )
        
        rich.print("\n[green]Medical Consultation Output:[/green]\n")
        rich.print(f"[green]{result.final_output}[/green]")

# 5. Run
if __name__ == "__main__":
    asyncio.run(main())