"""Route tests for portfolio app."""

from fasthtml.common import Client


def test_home(client):
    """Home page returns 200."""
    res = client.get("/")
    assert res.status_code == 200


def test_works(client):
    """Works page returns 200."""
    res = client.get("/works")
    assert res.status_code == 200


def test_cv(client):
    """CV page returns 200."""
    res = client.get("/cv")
    assert res.status_code == 200


def test_process(client):
    """Process page returns 200."""
    res = client.get("/process")
    assert res.status_code == 200


def test_now(client):
    """Now page returns 200."""
    res = client.get("/now")
    assert res.status_code == 200


def test_terminal(client):
    """Terminal page returns 200."""
    res = client.get("/terminal")
    assert res.status_code == 200


def test_gallery(client):
    """Gallery page returns 200."""
    res = client.get("/gallery")
    assert res.status_code == 200


def test_feed_json(client):
    """JSON feed returns 200."""
    res = client.get("/feed.json")
    assert res.status_code == 200


def test_feed_xml(client):
    """RSS feed returns 200."""
    res = client.get("/feed.xml")
    assert res.status_code == 200


import pytest


@pytest.fixture
def client():
    from portfolio_app.main import app
    return Client(app)
