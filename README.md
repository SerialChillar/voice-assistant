# Voice Assistant

A voice assistant I built in Python. You speak into the microphone and it answers out loud. The words from both sides are printed in the terminal as the conversation goes. You can talk over it and it stops to listen.

I made it to learn how to work with APIs and how voice agents are put together.

## How it works

The agent itself (its voice, system prompt and first message) is set up in the ElevenLabs dashboard. The Python script connects that agent to my microphone and speakers and prints the transcript. The system prompt holds my daily schedule, so I can ask it things like "what is on at 4 PM?"

## What I used

- Python 3.12
- ElevenLabs Conversational AI
- python-dotenv

## Setup

1. Install the packages:

```
pip install "elevenlabs[pyaudio]" python-dotenv
```

2. Create an agent on elevenlabs.io and an API key.
3. Make a file called `.env` in the project folder with these two lines:

```
AGENT_ID=your_agent_id
ELEVENLABS_API_KEY=your_api_key
```

4. Run it:

```
python main.py
```

Use headphones if you can, because the microphone can pick up the speaker.

## Notes

- The `.env` file is not in this repository, so you need your own keys.
- The free ElevenLabs plan has a small monthly allowance of conversation minutes.
- I plan to add a weather API next.
