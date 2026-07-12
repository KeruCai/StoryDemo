import json
from prompts import STORY_CONTRACT, CHARACTER_CONTRACT, NPC_CONTRACT, STORY_CONTINUE_CONTRACT
from llm import call_llm, run_llm_safe


def generate_story(state, no_state_reinject=False, use_json_fixer=True):
    character_json = json.dumps(state["character"], ensure_ascii=False)
    npc_json = json.dumps(state["npcs"], ensure_ascii=False)
    if no_state_reinject:
        character_json = json.dumps({})
        npc_json = json.dumps([])

    prompt = STORY_CONTRACT.format(
        world=state["world"],
        character_json=character_json,
        npc_json=npc_json
    )
    result = run_llm_safe(call_llm, prompt, use_json_fixer=use_json_fixer)
    return result

def generate_character(state):
    prompt = CHARACTER_CONTRACT.format(
        world=state["world"],
        role=state["role"],
        alignment=state["alignment"],
        name=state["name"],
        ability=state["ability"],
        past=state["past"],
        appearance=state["appearance"]
    )
    result = run_llm_safe(call_llm, prompt)
    return result


def generate_npc(state):
    prompt = NPC_CONTRACT.format(
        world=state["world"],
        name1=state["npcs"][0]["name"],
        relation1=state["npcs"][0]["relation"],
        ability1=state["npcs"][0]["ability"],
        past1=state["npcs"][0]["past"],
        name2=state["npcs"][1]["name"],
        relation2=state["npcs"][1]["relation"],
        ability2=state["npcs"][1]["ability"],
        past2=state["npcs"][1]["past"]
    )
    result = run_llm_safe(call_llm, prompt)

    print("----------------------------------------")
    print(result)
    print("----------------------------------------")
    return result


def build_character_card(character, npc, story):
    return {
        "character": character,
        "npc": npc,
        "story": story
    }

def generate_continue_story(state, no_state_reinject=False, use_json_fixer=True):
    character_json = json.dumps(state["character"], ensure_ascii=False)
    npc_json = json.dumps(state["npcs"], ensure_ascii=False)
    if no_state_reinject:
        character_json = json.dumps({})
        npc_json = json.dumps([])

    prompt = STORY_CONTINUE_CONTRACT.format(
        world=state["world"],
        character_json=character_json,
        npc_json=npc_json,
        choice=state["choice"],
        story=state["story"]["story"]
    )
    result = run_llm_safe(call_llm, prompt, use_json_fixer=use_json_fixer)
    return result