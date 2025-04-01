from dotenv import load_dotenv
import os

# Load env variables FIRST
load_dotenv()

# Check if the API key exists and set it explicitly
if "OPENAI_API_KEY" not in os.environ or not os.environ["OPENAI_API_KEY"]:
    raise ValueError("OPENAI_API_KEY not found in environment variables or .env file")

from crewai_tools import YoutubeChannelSearchTool

# Initialize the tool with a specific Youtube channel handle
yt_tool = YoutubeChannelSearchTool(youtube_channel_handle='@krishnaik06')