"""Offline smoke tests for the Radio Veseljak Discord bot."""
import main


def test_bot_has_commands():
    names = {command.name for command in main.bot.tree.get_commands()}
    assert {"radio", "stop"} <= names


def test_radio_url_is_https():
    assert main.RADIO_URL.startswith("https://")
