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
Generate 2 NPCs for the world: "{world}".

Return ONLY JSON array:

[
  {{
    "name": string,
    "relation": one of ["同行","亲友","师徒","上下级","敌对"],
    "personality": string
  }},
  ...
]

Rules:
- Must reflect world context
"""

STORY_CONTRACT = """
You are a narrative engine.

CRITICAL RULE:
You MUST treat character and NPC as immutable data.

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