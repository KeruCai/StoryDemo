WORLD_CONTRACT = """
You are a strict JSON generator.

Return ONLY valid JSON.

Schema:
{{
  "world": string,
  "reason": string
}}

World options (you may choose or generate):
都市生活 / 西方奇幻 / 国风玄幻 / 荒野求生 / 赛博朋克

Rules:
- Must be consistent
- No extra keys
"""

CHARACTER_CONTRACT = """
You are a character generation engine.

Input:
world: {world}
role: {role}
alignment: {alignment}
name: {name}
ability: {ability}
past: {past}
appearance: {appearance}

Return ONLY JSON:

{{
  "name": string,
  "appearance": string,
  "occupation": string,
  "ability": string,
  "personality": string
}}

Rules:
- No markdown
- No explanation
- Must be consistent with world
"""

NPC_CONTRACT = """
You are a character generation engine.
Generate 2 NPCs for the world: "{world}".

Return ONLY JSON array:

[
  {{
    "name": string,
    "relation": string,
    "personality": string
    "ability": string,
    "past": string
  }},
  ...
]

Rules:
- Must reflect world context
"""

STORY_CONTRACT = """
You are a narrative engine.

CRITICAL RULE:
- You MUST treat character and NPC as immutable data.
- Use Chinese

Input:
world: {world}
character: {character_json}
npc: {npc_json}

Output:
{{
  "story": string,
  "choices": [string, string]
}}

Rules:
- DO NOT modify character
- DO NOT invent new attributes
- Keep continuity strict
"""

CARD_PROMPT = """
生成角色卡总结：

包含：
- 基础信息
- NPC关系
- 剧情总结
- 角色成长标签

输出JSON
"""


STORY_CONTINUE_CONTRACT = """
You are a narrative engine. 

CRITICAL RULES:
- You MUST treat character and NPC as immutable data.
- You MUST NOT modify, add, or remove any attributes of character or NPC.
- You MUST maintain strict continuity with the existing story.
- You MUST respond in Chinese

Input:
current story: {story}
world: {world}
character: {character_json}
npc: {npc_json}
choice: {choice}

Output:
{{
  "story": string,
  "choices": [string, string]
}}

NARRATIVE GUIDELINES:
1. The new story segment must flow naturally from the user's {choice}.
2. Maintain consistent tone, style, and character voices.
3. Each new choice must lead to meaningfully different narrative branches.
4. Do not introduce characters or elements that don't exist in world/character/npc.
5. Keep the story engaging and emotionally resonant.

CONTINUITY CHECKLIST:
- [ ] Does this follow logically from the previous story?
- [ ] Are all character reactions consistent with their established traits?
- [ ] Is the world setting consistent with the world description?
- [ ] Are the new choices dramatically interesting and distinct?

Output must be pure JSON. Do not include any other text, explanations, or markdown formatting.
"""