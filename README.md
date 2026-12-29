# Riddle Chat

A multiplayer riddle game with global chat, streaks and a live leaderboard, built with Flask and Socket.IO.

## Run it

```sh
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000. Set `SECRET_KEY` to a long random value in production, and `PORT` to change the port.

| Command | What it does |
|---|---|
| `/riddle` | Get a riddle |
| `/hint` | Get a clue |
| `/chat hello` | Talk to everyone |
| `setname Ada` | Change your name |

Scores are kept in memory, so they reset when the server restarts.

## Test it

```sh
pip install pytest
python -m pytest
```
