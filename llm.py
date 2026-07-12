from openai import OpenAI
from dotenv import load_dotenv
import os

from json_fixer import safe_parse, extract_json_string
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

def call_llm(prompt):
    res = client.chat.completions.create(
        model="glm-4.5-air",
        messages=[
            {"role": "system", "content": "Return STRICT JSON only when requested."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8
    )
    return res.choices[0].message.content

def run_llm_safe(call_fn, prompt, schema="generic", use_json_fixer=True):
    raw = call_fn(prompt)
    if use_json_fixer:
        return safe_parse(raw, schema=schema)

    json_text = extract_json_string(raw)
    if not json_text:
        return None
    try:
        return json.loads(json_text)
    except json.JSONDecodeError:
        return None