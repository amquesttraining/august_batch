# Northstar Hotels voice agent

Maya is a voice agent that looks up and changes hotel reservations. A caller speaks in the browser (or from the terminal). LiveKit carries the audio. Speechmatics turns speech into text, OpenAI decides what to say and which booking tool to call, and Fish Audio speaks the reply. If Tavus credentials are set, a video avatar joins the same room.

Bookings live in memory inside the agent process. Restarting the agent restores the two sample reservations.

# Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install "livekit-plugins-tavus~=1.8"
```

```bash
source .venv/bin/activate
python agent.py dev
```