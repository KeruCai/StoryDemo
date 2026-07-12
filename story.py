import json
from prompts import STORY_CONTRACT, CHARACTER_CONTRACT, NPC_CONTRACT
from llm import call_llm, run_llm_safe


def generate_story(state):
    prompt = STORY_CONTRACT.format(
        world=state["world"],
        character_json=json.dumps(state["character"], ensure_ascii=False),
        npc_json=json.dumps(state["npc"], ensure_ascii=False)
    )
    result = run_llm_safe(call_llm, prompt)
    return result

def generate_character(world, role, alignment):
    prompt = CHARACTER_CONTRACT.format(
        world=world,
        role=role,
        alignment=alignment
    )
    result = run_llm_safe(call_llm, prompt)
    return result


def generate_npc(world):
    prompt = NPC_CONTRACT.format(
        world=world
    )
    result = run_llm_safe(call_llm, prompt)
    return result


def build_character_card(character, npc, story):
    return {
        "character": character,
        "npc": npc,
        "story": story
    }