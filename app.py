import streamlit as st
import json

from llm import call_llm
from prompts import *
from state import *
from story import generate_story, generate_character, generate_npc
from generator import pick_world, pick_role, pick_alignment
from utils import save_game, load_game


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
        state["step"] = STATE_STORY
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


# =====================
# ROLE
# =====================
elif state["step"] == STATE_ROLE:
    st.subheader("Step 2: 定位")

    if st.button("生成定位"):
        state["role"] = pick_role("random")
        state["step"] = STATE_ALIGNMENT
        st.rerun()


# =====================
# ALIGNMENT
# =====================
elif state["step"] == STATE_ALIGNMENT:
    st.subheader("Step 3: 立场")

    if st.button("生成立场"):
        state["alignment"] = pick_alignment("random")
        state["step"] = STATE_CHARACTER
        st.rerun()


# =====================
# CHARACTER
# =====================
elif state["step"] == STATE_CHARACTER:
    st.subheader("Step 4: 角色生成")

    if st.button("生成角色 + NPC"):
        state["character"] = generate_character(
            state["world"],
            state["role"],
            state["alignment"]
        )

        state["npc"] = generate_npc(state["world"])

        state["step"] = STATE_STORY
        st.rerun()

    st.text(state["character"])


# =====================
# STORY
# =====================
elif state["step"] == STATE_STORY:
    st.subheader("Step 5: 剧情")

    if st.button("生成剧情"):
        state["story"] = generate_story(
            state["character"],
            state["npc"],
            state["world"]
        )
        state["step"] = STATE_END
        st.rerun()

    st.text(state["story"])


# =====================
# END
# =====================
elif state["step"] == STATE_END:
    st.subheader("结算 / 角色卡")

    st.write(state["story"])

    if st.button("保存（二周目）"):
        save_game({
            "world": state["world"],
            "character": state["character"],
            "npc": state["npc"],
            "story": state["story"]
        })
        st.success("已保存")