# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Emkay's Quest: a big fairy-tale voice adventure for ovos-skill-adventure.

Old King Mark the First (the Mark 1: an oval face, ring eyes, a pixel mouth)
is fading, and Storyland's fairy tales are getting mixed up. Young Emkay must
find the Storyteller's Mirror, the Tinderbox and the Golden Goose, with help
from the crown prince Mark the Second - Clumsy Hans. The adventure is data
(adventure.json, locale/<lang>/adventure.json, pictures/*.svg);
ovos-skill-adventure finds it through the entry point "ovos.adventure" and
plays it.
"""
from pathlib import Path


def folder():
    """Where the adventure's files are."""
    return Path(__file__).resolve().parent
