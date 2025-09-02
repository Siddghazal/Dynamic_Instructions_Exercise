from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich


# 1. TravelContext class
class Traveler(BaseModel):
    trip_type: str
    traveler_profile: str

# 2. Traveler instance
travelerOne = Traveler(
    trip_type="Cultural",
    traveler_profile="Family"
)

# 3. Dynamic instructions function
async def travel_dynamic_instructions(ctx: RunContextWrapper[Traveler], agent: Agent):
    if ctx.context.trip_type == "Adventure" and ctx.context.traveler_profile == "Solo":

        return """
        Suggest exciting activities, focus on safety tips, recommend social hostels 
        and group tours for meeting people."""
    
    elif ctx.context.trip_type == "Cultural" and ctx.context.traveler_profile == "Family":

        return """
        Focus on educational attractions, kid-friendly museums, interactive 
        experiences, family accommodations."""
    
    elif ctx.context.trip_type == "Business" and ctx.context.traveler_profile in ["Executive", "Doctor", "Medical_Student"]:
        
        return """
        Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."""
    

# 4. Define the agent
travel_agent = Agent(
    name="Travel Planning Agent",
    instructions=travel_dynamic_instructions,
)

# 5. Main function
async def main():
    with trace("Travel Planner Dynamic Instructions"):
        result = await Runner.run(
            travel_agent,
            'Plan a trip for me.',
            run_config=config, 
            context=travelerOne 
        )
        
        rich.print(f"\n--- Output ---\n")
        rich.print(f"[light_sky_blue1]{result.final_output}[/light_sky_blue1]")

if __name__ == "__main__":
    asyncio.run(main())
