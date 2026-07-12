import json
import re
import ast


# =========================
# 1. 提取 JSON 字符串
# =========================
def extract_json_string(text: str):
    """
    尝试从任意LLM输出中提取 JSON 字符串
    """

    if not text:
        return None

    # 1) 去 markdown ```json
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # 2) 找第一个 { 到最后一个 }
    first = text.find("{")
    last = text.rfind("}")

    if first == -1 or last == -1:
        return None

    return text[first:last+1]


# =========================
# 2. 宽松 JSON 解析
# =========================
def parse_json_loose(json_str: str):
    """
    尝试多种方式解析 JSON
    """

    if not json_str:
        return None

    # 1. 标准 JSON
    try:
        return json.loads(json_str)
    except:
        pass

    # 2. python literal（处理单引号）
    try:
        return ast.literal_eval(json_str)
    except:
        pass

    return None


# =========================
# 3. JSON 修复主函数
# =========================
def fix_json(text: str):
    """
    主入口：从 LLM 输出中恢复 JSON
    """

    json_str = extract_json_string(text)
    if not json_str:
        return None

    data = parse_json_loose(json_str)
    return data


# =========================
# 4. Schema 修复（补字段）
# =========================
def normalize_world(data):
    if not isinstance(data, dict):
        return {"world": "都市生活"}

    if "world" not in data or not data["world"]:
        data["world"] = "都市生活"

    return data


def normalize_character(data):
    if not isinstance(data, dict):
        return {
            "name": "Unknown",
            "appearance": "",
            "occupation": "",
            "ability": "",
            "personality": ""
        }

    defaults = {
        "name": "Unknown",
        "appearance": "",
        "occupation": "",
        "ability": "",
        "personality": ""
    }

    for k, v in defaults.items():
        if k not in data or not data[k]:
            data[k] = v

    return data


def normalize_npc(data):
    if not isinstance(data, list):
        return []

    cleaned = []
    for npc in data:
        if not isinstance(npc, dict):
            continue

        cleaned.append({
            "name": npc.get("name", "NPC"),
            "relation": npc.get("relation", "同行"),
            "personality": npc.get("personality", "")
        })

    return cleaned


# =========================
# 5. 一键安全入口
# =========================
def safe_parse(text, schema="generic"):
    """
    schema:
      - world
      - character
      - npc
      - generic
    """

    data = fix_json(text)

    if schema == "world":
        return normalize_world(data)

    if schema == "character":
        return normalize_character(data)

    if schema == "npc":
        return normalize_npc(data)

    return data