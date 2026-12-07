import os
import signal

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# Read the keys from the .env file
load_dotenv()
agent_id = os.getenv("AGENT_ID")
api_key = os.getenv("ELEVENLABS_API_KEY")

client = ElevenLabs(api_key=api_key)

conversation = Conversation(
    client,
    agent_id,
    requires_auth=bool(api_key),
    # Uses your default microphone and speakers
    audio_interface=DefaultAudioInterface(),
    # Live transcript in the terminal
    callback_agent_response=lambda text: print(f"Assistant: {text}"),
    callback_user_transcript=lambda text: print(f"You: {text}"),
)

# Press Ctrl+C to end the conversation cleanly
signal.signal(signal.SIGINT, lambda sig, frame: conversation.end_session())

print("Starting... speak after the assistant greets you. Press Ctrl+C to stop.")
conversation.start_session()
conversation_id = conversation.wait_for_session_end()
print(f"Conversation ID: {conversation_id}")