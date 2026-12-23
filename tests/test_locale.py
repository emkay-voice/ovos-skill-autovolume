"""Every language: the intents match what they should and nothing else, and the texts are all there."""
import json
from pathlib import Path

import pytest
from padacioso import IntentContainer
from padacioso.bracket_expansion import expand_parentheses

import ovos_skill_autovolume

ROOT = Path(ovos_skill_autovolume.__file__).resolve().parent / "locale"
#: Emkay's languages (emkay-voice/design's languages.json) have every text. Other
#: languages come one file at a time from OVOS Localize, so they may be partial.
LANGS = ["ca-ES", "da-DK", "de-DE", "en-US", "es-ES", "eu-ES", "fr-FR", "gl-ES", "it-IT", "nb-NO", "nl-NL",
         "pt-BR", "pt-PT", "sv-SE"]
INTENTS = ["enable", "disable", "forget", "status"]
DIALOGS = ["enabled", "disabled", "forgotten", "status_on", "status_on_learned",
           "status_on_learned_one", "status_off", "not_installed"]
EXAMPLE_INTENTS = ["enable", "disable", "status", "forget"]     # the order of skill.json's examples

#: ordinary volume commands belong to the volume skill, not to this one
NOT_OURS = {
    "en-US": ["turn the volume up", "set the volume to five", "volume down", "mute the volume"],
    "da-DK": ["skru op for lyden", "sæt lydstyrken til fem", "skru ned", "slå lyden fra"],
    "de-DE": ["mach lauter", "stell die lautstärke auf fünf", "leiser bitte"],
}


def lines(lang, name, ext):
    return [ln.strip() for ln in (ROOT / lang / f"{name}.{ext}").read_text(encoding="utf-8").splitlines()
            if ln.strip()]


def container(lang):
    c = IntentContainer()
    for name in INTENTS:
        c.add_intent(name, lines(lang, name, "intent"))
    return c


@pytest.mark.parametrize("lang", LANGS)
def test_every_phrase_finds_its_own_intent(lang):
    c = container(lang)
    for name in INTENTS:
        for template in lines(lang, name, "intent"):
            for utt in expand_parentheses(template):
                got = c.calc_intent(utt)
                assert got["name"] == name, f"{lang}: {utt!r} went to {got['name']}, not {name}"


@pytest.mark.parametrize("lang", LANGS)
def test_skill_json(lang):
    data = json.loads((ROOT / lang / "skill.json").read_text(encoding="utf-8"))
    assert data["skill_id"] == "ovos-skill-autovolume.emkay-voice"
    assert data["author"] == "emkay-voice" and data["license"] == "Apache-2.0"
    assert data["name"] and data["description"] and data["tags"]
    c = container(lang)
    for example, name in zip(data["examples"], EXAMPLE_INTENTS):
        utt = example.lower().replace("-", " ")
        assert c.calc_intent(utt)["name"] == name, f"{lang}: example {example!r}"


@pytest.mark.parametrize("lang", LANGS)
def test_dialogs(lang):
    for name in DIALOGS:
        assert lines(lang, name, "dialog"), f"{lang}/{name}.dialog is empty"
    assert all("{points}" in ln for ln in lines(lang, "status_on_learned", "dialog"))


@pytest.mark.parametrize("lang", sorted(NOT_OURS))
def test_ordinary_volume_commands_are_not_ours(lang):
    c = container(lang)
    for utt in NOT_OURS[lang]:
        assert c.calc_intent(utt)["name"] is None, f"{lang}: {utt!r}"
