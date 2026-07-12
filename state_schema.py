from typing import TypedDict, List, Dict, Any


class Character(TypedDict):
    name: str
    appearance: str
    occupation: str
    ability: str
    personality: str


class NPC(TypedDict):
    name: str
    relation: str
    personality: str


class GameState(TypedDict):
    step: str
    world: str
    role: str
    alignment: str
    character: Character
    npc: List[NPC]
    story: str