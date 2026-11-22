"""Auto volume by voice: turn it on and off, ask how it stands, make it forget.

The measuring and the volume itself are done by
ovos-audio-transformer-plugin-autovolume, which runs in the listener. This
skill only talks to it over the bus (ovos.autovolume.*) and says what it
answered. If the plugin isn't there to answer, the skill says auto volume isn't
set up on this device.
"""
from __future__ import annotations

from ovos_bus_client.message import Message
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill

#: how long to wait for the plugin's answer
TIMEOUT = 2.0


class AutoVolumeSkill(OVOSSkill):

    def _ask(self, command: str):
        """Send ovos.autovolume.<command> and return the plugin's answer, or None."""
        reply = self.bus.wait_for_response(Message(f"ovos.autovolume.{command}"), timeout=TIMEOUT)
        if reply is None:
            self.speak_dialog("not_installed")
        return reply

    @intent_handler("enable.intent")
    def handle_enable(self, message):
        if self._ask("enable"):
            self.speak_dialog("enabled")

    @intent_handler("disable.intent")
    def handle_disable(self, message):
        if self._ask("disable"):
            self.speak_dialog("disabled")

    @intent_handler("forget.intent")
    def handle_forget(self, message):
        if self._ask("forget"):
            self.speak_dialog("forgotten")

    @intent_handler("status.intent")
    def handle_status(self, message):
        reply = self._ask("status")
        if not reply:
            return
        if not reply.data.get("enabled"):
            self.speak_dialog("status_off")
            return
        points = int(reply.data.get("points") or 0)
        if points == 1:
            self.speak_dialog("status_on_learned_one")
        elif points:
            self.speak_dialog("status_on_learned", {"points": points})
        else:
            self.speak_dialog("status_on")
