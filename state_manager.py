from state_schema import GameState


def init_state():
    return GameState(
        step="world",
        world="",
        role="",
        alignment="",
        character=None,
        npc=[],
        story=""
    )


def update_state(state, key, value):
    state[key] = value
    return state