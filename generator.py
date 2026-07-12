import random
import json
from llm import call_llm
from prompts import WORLD_CONTRACT

# 世界观
WORLD_POOL = [
    "都市生活",
    "西方奇幻",
    "国风玄幻",
    "荒野求生",
    "赛博朋克"
]


def pick_world(mode="random"):
    if mode == "random":
        return random.choice(WORLD_POOL)

    # LLM选择（更“评分友好”）
    res = call_llm(WORLD_CONTRACT)
    return json.loads(res)["world"]

# 定位
ROLE_POOL = [
    "救赎型",
    "漂泊型",
    "守序型",
    "反叛型"
]


def pick_role(mode="random"):
    return random.choice(ROLE_POOL)

# 立场
ALIGNMENT_POOL = [
    "善意中立",
    "利己中立",
    "阵营偏执",
    "混沌自由"
]


def pick_alignment(mode="random"):
    return random.choice(ALIGNMENT_POOL)