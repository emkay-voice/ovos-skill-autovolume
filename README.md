# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-autovolume/main/icon.png' card_color='#0097A7' width='50' height='50' style='vertical-align:bottom'/> Auto volume

Your OVOS speaks up when the room is noisy and softly when it's quiet, and
learns the volume you like from the times you set it yourself. This skill is
the voice for it: turn it on and off, ask how it stands, or make it forget
what it has learned.

The listening and the volume are done by
[ovos-audio-transformer-plugin-autovolume](https://github.com/emkay-voice/ovos-audio-transformer-plugin-autovolume),
which comes with the skill. It only measures how loud the room is, on the
device; nothing is recorded or sent. How it works and how to set it up is in
its README.

It is part of [Emkay](https://github.com/emkay-voice/emkay) and works on any
[OpenVoiceOS](https://openvoiceos.org).

[![Build](https://github.com/emkay-voice/ovos-skill-autovolume/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-skill-autovolume/actions/workflows/publish.yml)
[![PyPI version](https://img.shields.io/pypi/v/ovos-skill-autovolume.svg)](https://pypi.org/project/ovos-skill-autovolume/)

## Usage

```
"turn on auto volume"
"turn off auto volume"
"is auto volume on"                         it also says how much it has learned from you
"forget what you learned about the volume"  start over

"slå automatisk lydstyrke til"              (Danish)
"er automatisk lydstyrke slået til"
"glem hvad du har lært om lydstyrken"
```

Teaching it needs no words: just set the volume the way you want it ("louder",
"set the volume to 4", the slider), and the plugin remembers what you chose at
that noise level.

It speaks every language Emkay does: English, Danish, German, Spanish,
French, Italian, Dutch, Portuguese (Portugal and Brazil), Catalan, Basque and
Galician. The Basque and Galician texts would welcome a native speaker's
review.

## Install

```bash
pip install ovos-skill-autovolume
```

This also installs the plugin, but OVOS only runs it once it is named in the
`audio_transformers` section of `mycroft.conf`:

```json
{
  "audio_transformers": {
    "ovos-audio-transformer-plugin-autovolume": {}
  }
}
```

Without it the skill says that auto volume isn't set up on this device.

In Emkay the listener doesn't feed audio transformers yet; that is
[emkay#105](https://github.com/emkay-voice/emkay/issues/105).

## History

In the Mycroft days this was my
[auto-volume-skill](https://github.com/andlo/auto-volume-skill) (2018), with an
ear for an icon and "set auto volume on" to start it. This is new code under
Apache-2.0, split the OVOS way: the plugin listens, the skill talks.

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-autovolume/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
