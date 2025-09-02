from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich

# 1. Context class
class Passenger(BaseModel):
    seat_preference: str  # window, aisle, middle, any
    travel_experience: str  # first_time, occasional, frequent, premium

# 2. Passenger instance
passenger_window_first = Passenger(seat_preference="window", travel_experience="first_time")
passenger_middle_frequent = Passenger(seat_preference="middle", travel_experience="frequent")
passenger_any_premium = Passenger(seat_preference="any", travel_experience="premium")

# 3. Dynamic instructions function
async def airline_instructions(ctx: RunContextWrapper[Passenger], agent: Agent):
    seat = ctx.context.seat_preference.lower()
    experience = ctx.context.travel_experience.lower()
    
    if seat == "window" and experience == "first_time":
        return """
        Explain window seat benefits, mention scenic views, and reassure about flight experience.
        Keep it friendly and simple.
        """
    elif seat == "middle" and experience in ["frequent", "occasional"]:
        return """
        Acknowledge the compromise of a middle seat, suggest strategies to make it comfortable,
        and offer alternatives.
        """
    elif seat == "any" and experience == "premium":
        return """
        Highlight luxury options, upgrades, and priority boarding.
        Keep tone sophisticated.
        """
    else:
        return "Provide general seat advice in a clear and helpful manner."

# 4. Agent
airline_agent = Agent(
    name="Airline Agent",
    instructions=airline_instructions
)

# 5. Runner
async def main():
    passengers = [
        passenger_window_first,
        passenger_middle_frequent,
        passenger_any_premium
    ]
    with trace(f"Passenger Seat Advice"):
            result = await Runner.run(
                airline_agent,
                'I need help choosing my seat.',
                run_config=config, 
                context=passenger_window_first  
            )
            rich.print(f"\n--- Passenger ---\n")
            rich.print(f"[orange3]{result.final_output}[/orange3]")

if __name__ == "__main__":
    asyncio.run(main())
