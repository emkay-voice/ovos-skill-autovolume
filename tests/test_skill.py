"""The handlers: the right bus messages, the right answer, and a polite one when the plugin isn't there."""
from unittest.mock import MagicMock

import pytest
from ovos_bus_client.message import Message

import ovos_skill_autovolume as sk


@pytest.fixture
def skill(monkeypatch):
    monkeypatch.setattr(sk.OVOSSkill, "__init__", lambda self, *a, **k: None)
    s = sk.AutoVolumeSkill()
    bus = MagicMock()
    bus.answer = {"enabled": True, "points": 0}

    def wait(msg, timeout=None):
        bus.asked = msg.msg_type
        return None if bus.answer is None else Message(msg.msg_type + ".response", bus.answer)
    bus.wait_for_response.side_effect = wait
    monkeypatch.setattr(sk.AutoVolumeSkill, "bus", bus, raising=False)
    s.speak_dialog = MagicMock()
    return s


def said(s):
    return [(c.args[0], c.args[1] if len(c.args) > 1 else None) for c in s.speak_dialog.call_args_list]


@pytest.mark.parametrize("handler,command,dialog", [
    ("handle_enable", "enable", "enabled"),
    ("handle_disable", "disable", "disabled"),
    ("handle_forget", "forget", "forgotten"),
])
def test_commands(skill, handler, command, dialog):
    getattr(skill, handler)(Message("x"))
    assert skill.bus.asked == f"ovos.autovolume.{command}"
    assert said(skill) == [(dialog, None)]


@pytest.mark.parametrize("answer,expected", [
    ({"enabled": False, "points": 3}, ("status_off", None)),
    ({"enabled": True, "points": 0}, ("status_on", None)),
    ({"enabled": True, "points": 1}, ("status_on_learned_one", None)),
    ({"enabled": True, "points": 4}, ("status_on_learned", {"points": 4})),
])
def test_status(skill, answer, expected):
    skill.bus.answer = answer
    skill.handle_status(Message("x"))
    assert skill.bus.asked == "ovos.autovolume.status"
    assert said(skill) == [expected]


@pytest.mark.parametrize("handler", ["handle_enable", "handle_disable", "handle_forget", "handle_status"])
def test_plugin_not_there(skill, handler):
    skill.bus.answer = None
    getattr(skill, handler)(Message("x"))
    assert said(skill) == [("not_installed", None)]


def test_against_the_real_plugin(tmp_path):
    """The skill's messages are the ones the plugin answers."""
    from ovos_utils.fakebus import FakeBus
    from ovos_audio_transformer_plugin_autovolume import AutoVolumePlugin
    bus = FakeBus()
    plugin = AutoVolumePlugin({"state_file": str(tmp_path / "av.json")})
    plugin.bind(bus)
    try:
        for command, enabled in (("disable", False), ("enable", True), ("status", True), ("forget", True)):
            r = bus.wait_for_response(Message(f"ovos.autovolume.{command}"), timeout=sk.TIMEOUT)
            assert r is not None and r.data["enabled"] is enabled
    finally:
        plugin.default_shutdown()
