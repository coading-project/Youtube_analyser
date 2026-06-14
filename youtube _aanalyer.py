from textwrap import dedent
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools
from dotenv import load_dotenv

load_dotenv()

youtube_agent = Agent(
    name="YouTube Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[YouTubeTools()],
    instructions=dedent("""
        You are an expert YouTube content analyst 🎓

        1. Video Overview
        2. Content Type Identification
        3. Content Organization

        ...
    """),
    add_datetime_to_context=True,
    markdown=True,
)

youtube_agent.print_response(
    "Analyze this YouTube video in detail: https://youtu.be/PGUdWfB8nLg?si=lOxCKQKfLR-efPcH",
    stream=True,
)