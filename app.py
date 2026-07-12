import streamlit as st
import json

from llm import call_llm
from prompts import *
from state import *
from story import generate_story, generate_character, generate_npc, generate_continue_story
from generator import pick_world, pick_role, pick_alignment
from utils import save_game, load_game

def custom_character(state):
    role_name = st.text_input("角色名")
    appearance = st.text_input("外貌")
    ability = st.text_input("能力/技能")
    story = st.text_area("故事/背景")

    state["name"] = role_name
    state["appearance"] = appearance
    state["ability"] = ability
    state["past"] = story

def custom_npc(state):
    if "npcs" not in state:
        state["npcs"] = []
    
    # 确保列表长度足够
    while len(state["npcs"]) < 2:
        state["npcs"].append({})

    for i in range(2):
        name = st.text_input(f"NPC {i+1} 名字")
        relation = st.text_input(f"NPC {i+1} 关系")
        ability = st.text_input(f"NPC {i+1} 能力/技能")
        past = st.text_area(f"NPC {i+1} 故事/背景")
        state["npcs"][i]["name"] = name
        state["npcs"][i]["relation"] = relation
        state["npcs"][i]["ability"] = ability
        state["npcs"][i]["past"] = past

st.title("纯对话式文字故事 Demo")

# =====================
# INIT STATE
# =====================
if "state" not in st.session_state:
    st.session_state.state = {
        "step": STATE_WORLD,
        "world": None,
        "role": None,
        "alignment": None,
        "character": None,
        "npc": None,
        "story": None
    }

state = st.session_state.state


# =====================
# LOAD SAVE (二周目)
# =====================
st.sidebar.title("二周目系统")

if st.sidebar.button("加载存档"):
    data = load_game()
    if data:
        state["world"] = data["world"]
        state["character"] = data["character"]
        state["npc"] = data["npc"]
        state["story"] = data["story"]
        state["step"] = STATE_END
        state["continue"] = 1
        
        st.success("二周目加载成功")
        st.rerun()


# =====================
# WORLD
# =====================
if state["step"] == STATE_WORLD:
    st.subheader("Step 1: 世界观")

    if st.button("随机世界观"):
        state["world"] = pick_world("random")
        state["step"] = STATE_ROLE
        st.rerun()
    
    if st.button("都市生活"):
        state["world"] = "都市生活"
        state["step"] = STATE_ROLE
        st.rerun()

    if st.button("西方奇幻"):
        state["world"] = "西方奇幻"
        state["step"] = STATE_ROLE
        st.rerun()

    if st.button("国风玄幻"):
        state["world"] = "国风玄幻"
        state["step"] = STATE_ROLE
        st.rerun()

    if st.button("荒野求生"):
        state["world"] = "荒野求生"
        state["step"] = STATE_ROLE
        st.rerun()

    if st.button("赛博朋克"):
        state["world"] = "赛博朋克"
        state["step"] = STATE_ROLE
        st.rerun()


# =====================
# ROLE
# =====================
elif state["step"] == STATE_ROLE:
    st.subheader("Step 2: 选择主角定位")

    if st.button("生成定位"):
        state["role"] = pick_role("random")
        state["step"] = STATE_ALIGNMENT
        st.rerun()

    custom_role = st.text_input("自定义定位")
    if custom_role:
        if st.button("确认"):
            state["role"] = custom_role
            state["step"] = STATE_ALIGNMENT
            st.rerun()



# =====================
# ALIGNMENT
# =====================
elif state["step"] == STATE_ALIGNMENT:
    st.subheader("Step 3: 选择主角立场立场")

    if st.button("生成立场"):
        state["alignment"] = pick_alignment("random")
        state["step"] = STATE_CHARACTER
        st.rerun()
    
    custom_alignment = st.text_input("自定义立场")
    if custom_alignment:
        if st.button("确认"):
            state["alignment"] = custom_alignment
            state["step"] = STATE_CHARACTER
            st.rerun()


# =====================
# CHARACTER
# =====================
elif state["step"] == STATE_CHARACTER:
    st.subheader("Step 4: 角色生成")

    state["continue"] = 0
    state["choice"] = None

    if st.button("生成角色 + NPC"):
        state["character"] = generate_character(
            state
        )

        state["npc"] = generate_npc(state)

        state["step"] = STATE_STORY
        st.rerun()

    custom_character(state)
    custom_npc(state)

    if st.button("确认自定义角色"):
        state["character"] = generate_character(
            state
        )
        state["step"] = STATE_STORY
        st.rerun()


# =====================
# STORY
# =====================
elif state["step"] == STATE_STORY:
    if not state["continue"]:
        st.subheader("Step 5: 剧情")
    else:
        st.subheader("剧情")
        st.write(state["story"]["story"])
        st.write(state["choice"])
    if st.button("生成剧情"):
        if not state["continue"]:
            state["story"] = generate_story(
                state
            )
            state["step"] = STATE_END
            st.rerun()
        else:
            state["story"] = generate_continue_story(
                state
            )
            state["step"] = STATE_END
            st.rerun()



# =====================
# END
# =====================
elif state["step"] == STATE_END:
    st.subheader("结算 / 角色卡")

    print(type(state["story"]))
    data = state["story"]
    st.write(data["story"])
    
    if st.button(data["choices"][0]):
        state["continue"] = 1
        state["choice"] = data["choices"][0]
        state["step"] = STATE_STORY
        st.rerun()

    if st.button(data["choices"][1]):
        state["continue"] = 1
        state["choice"] = data["choices"][1]
        state["step"] = STATE_STORY
        st.rerun()

    if st.button("保存存档点"):
        save_game({
            "world": state["world"],
            "character": state["character"],
            "npc": state["npcs"],
            "story": state["story"]
        })
        st.success("已保存")


if state["world"]:
    st.sidebar.write(f"世界观: {state['world']}")
if state["character"]:
    st.sidebar.write(f"角色: {state['character']["name"]}")

print(state)



