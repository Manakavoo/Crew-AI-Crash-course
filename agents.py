import utils.session
from crewai import Agent
from dotenv import load_dotenv
import os

# Load env variables FIRST
load_dotenv()

# Now import tools AFTER environment setup
from tools import yt_tool

# Define model after environment is set up
model_name = "gpt-4o-mini" # Example model name, replace with actual model if needed

## Create a senior blog content researcher
blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for the topic {topic} from the provided YT channel',
    verbose=True,
    memory=True,
    backstory=(
       "Expert in understanding videos in AI Data Science, Machine Learning And GEN AI and providing suggestion" 
    ),
    tools=[yt_tool],
    llm=model_name,
    allow_delegation=True
)

## Creating a senior blog writer agent with YT tool
blog_writer = Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft "
        "engaging narratives that captivate and educate, bringing new "
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    llm=model_name,
    allow_delegation=False
)