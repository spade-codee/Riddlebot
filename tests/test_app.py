import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import app as game  # noqa: E402


@pytest.fixture
def player(monkeypatch):
    game.leaderboard.clear()
    monkeypatch.setattr(game, "fetch_api_riddle", lambda: {"q": "What ticks?", "a": "clock", "answered": None})

    def join():
        http = game.app.test_client()
        http.get("/")
        client = game.socketio.test_client(game.app, flask_test_client=http)
        client.get_received()
        return client

    return join


def say(client, text):
    client.send(text)
    events = {}
    for event in client.get_received():
        events[event["name"]] = event["args"] if event["name"] == "message" else event["args"][0]
    return events


def test_right_answer_updates_points_and_streak(player):
    client = player()
    say(client, "/riddle")
    assert say(client, "Clock")["score"] == {"points": 1, "streak": 1}


def test_any_wrong_answer_resets_streak(player):
    client = player()
    say(client, "/riddle")
    say(client, "clock")
    say(client, "/riddle")
    assert say(client, "bottle")["score"] == {"points": 0, "streak": 0}


def test_name_in_use_cannot_be_taken(player):
    ada, bola = player(), player()
    say(ada, "setname Ada")
    game.leaderboard["Ada"] = 9
    assert "username" not in say(bola, "setname ada")
    assert game.leaderboard["Ada"] == 9


def test_chat_and_names_keep_their_capitals(player):
    client = player()
    assert say(client, "setname Ada")["username"] == "Ada"
    assert say(client, "/chat Hello Lagos")["global_message"] == "Ada: Hello Lagos"
