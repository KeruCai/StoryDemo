纯对话式文字故事游戏 Demo 设计文档（design.md）
# 一、核心定义
## 1.1 项目任务

开发一款基于 AI 的纯文字双向对话式冒险游戏。系统以自然语言交互为核心，通过玩家输入与 AI 生成内容共同推进剧情，为玩家提供短篇、高自由度的角色扮演体验。

## 1.2 解决的问题

1. 传统文字冒险游戏通常依赖预设剧情树和固定分支，玩家能够进行的行为受到脚本限制，重复游玩时体验趋于一致；
2. 开放式 AI 对话虽然自由度较高，却容易出现剧情缺乏连贯性、角色设定难以保持一致、游戏过程缺少可持续记录等问题。

本项目希望结合规则约束与 AI 内容生成能力，在保证剧情连贯性的同时，提高玩家交互自由度，并支持角色信息的持续保存与复用。

## 1.3 核心目标

构建一套支持多世界观的 AI 文字冒险系统，使玩家能够：

- 自由创建和塑造角色；
- 通过自然语言或选项推进短篇冒险剧情；
- 在 AI 保持剧情一致性的基础上获得较高的交互自由度；
- 自动生成并保存可复用的角色卡，为后续冒险提供连续的角色数据。

本项目不包含：

- 图形化场景与角色画面；
- 复杂的 UI 交互系统；
- 数值养成、战斗等大型游戏机制

## 1.3 角色自由度原则
- 玩家可自由定义主角
- 不强制固定人设
- 系统仅提供“基底”，不限制最终人格走向
- 不选则系统随机生成
# 二、角色系统设计
## 2.1 角色数量与控制权
- 单局包含 1名主角、2个名NPC
- 主角：玩家操控角色（唯一可控）
- NPC：系统根据玩家选择的语境生成NPC（不可控）
- 玩家可指定操控角色，但不可中途更改
## 2.2 角色关系系统（主角 ↔ NPC）

系统在开局随机生成主角与NPC之间关系类型：

1. 同行同伴（平等结伴）
2. 至亲亲友（家人 / 挚友）
3. 授业师生（师徒 / 导师）
4. 从属关系（上级 / 下属）
5. 对立敌对（宿敌 / 博弈关系）
# 三、角色基底系统（可选/随机）
## 3.1 基底三选一结构

每局开局选择以下三项：

（1）世界观（5选1）
- 都市生活
- 西方奇幻
- 国风玄幻
- 荒野求生
- 赛博朋克

（2）角色定位（4选1）
- 救赎型
- 漂泊型
- 守序型
- 反叛型

（3）核心立场（4选1）
- 善意中立
- 利己中立
- 阵营偏执
- 混沌自由
## 3.2 扩展自由输入项

以下内容由玩家输入或由 LLM 生成：

- 身份 / 职业
- 专属能力
- 外观特征
# 四、角色档案结构

最终角色由以下字段构成：

- 世界观
- 角色定位
- 核心立场
- 身份 / 职业
- 专属能力
- 外观特征
- 与NPC的关系（系统生成补全）
# 五、全局权限设计
## 5.1 玩家权限
1. 可创建 2 个角色（单局）

2. 可选择或随机基底 （世界观、角色定位、核心立场）

3. 可自由输入 3 类核心设定 （身份/职业、专属能力、外观特征）

4. 可完全塑造角色背景与行为

## 5.2 系统权限
1. 自动生成NPC
2. 自动补全角色关系
3. 驱动剧情发展
4. 根据设定动态调整叙事细节

# 六、Demo流程
## Step 1：基底选择

系统依次提供：

- 世界观（自定义 / 或随机）
- 角色定位（自定义 / 或随机）
- 核心立场（自定义 / 或随机）

其他字段：

- 身份 / 能力 / 外观 → 玩家输入或系统生成
## Step 2：角色人设构建（逐项输入）

系统逐条提问：

- 角色名称
- 外貌特征
- 身份 / 职业
- 专属能力
- 角色过往事件（可跳过）

每项均提供：

- 自由输入
- 系统生成（可选）
## Step 3：短篇剧情生成

系统基于设定生成线性短篇剧情：

- 自动生成 2 名NPC
- 自动补全 NPC 与玩家角色关系
- 生成适配世界观的冒险剧情
- 可包含少量分支选择

原则：

- 不强制改变角色设定
- 仅叠加“行为标签”
- 尊重玩家初始设定
## Step 4：角色卡结算

系统生成本局角色卡（可存档）：

包含：

- 基底设定
- 玩家人设
- 剧情衍生标签
- NPC关系
- 结局文本

输出结果用于：

- 存档
- 迭代复用
- 重塑角色关系
# 七、硬性规则（系统约束）
1. 不限制角色道德与三观（允许敌对 / 黑暗设定）
2. 基底仅作为“初始倾向”，可被完全覆盖
3. 单局仅生成一个主线角色体系
4. 不引入数值系统（如好感度 / 战力值）
5. 所有关系由叙事驱动，不做数值化表达
# 八、示例流程（Demo演示）
## 8.1 基底选择
- 世界观：都市生活
- 角色定位：反叛型
- 核心立场：利己中立
## 8.2 角色设定
- 名称：沈烬
- 外貌：黑衣、银戒、眉眼冷淡
- 职业：杀手
- 能力：读心
- 过往：曾被同伴背叛
## 8.3 剧情表现
- 都市秘案调查
- NPC持续阻拦主角
- 双方存在博弈与对抗关系
- 行为驱动剧情推进
## 8.4 结算结果

生成角色卡

保存：

- 当前关系结构
- 剧情行为标签
- 可复用基底数据

# Mermaid架构图代码

```mermaid
flowchart TD
    ROOT["storyDemo/"]
    ROOT --> APP["app.py — 主入口 UI"]
    ROOT --> STORY["story.py — 生成逻辑"]
    ROOT --> LLM["llm.py — API 调用"]
    ROOT --> PROMPTS["prompts.py — Prompt"]
    ROOT --> GEN["generator.py — 随机池"]
    ROOT --> STATE["state.py — 状态常量"]
    ROOT --> SCHEMA["state_schema.py — TypedDict"]
    ROOT --> SM["state_manager.py — 状态管理"]
    ROOT --> FIX["json_fixer.py — JSON 修复"]
    ROOT --> UTILS["utils.py — 存档"]
    ROOT --> REQ["requirements.txt"]
    ROOT --> DATA["data/save.json"]

```

# 业务上下文与核心容器
```mermaid
flowchart TD
    %% ========== 外部角色 ==========
    User(["👤 玩家<br/>选择世界观 / 角色 / 分支"])
    LLM_API(["☁️ 智谱 GLM API<br/>open.bigmodel.cn"])
    FS(["💾 本地文件系统<br/>data/save.json"])

    %% ========== 业务上下文 ==========
    subgraph CTX["业务上下文：纯对话式文字故事"]
        CTX_DESC["玩家逐步设定世界观与角色，<br/>由 AI 生成剧情与分支选项，<br/>支持存档与二周目续写"]
    end

    %% ========== 系统边界 ==========
    subgraph SYS["storyDemo 系统"]
        subgraph UI["表现层 · Streamlit UI"]
            APP["app.py<br/>页面路由 / 步骤控制 / 用户交互"]
        end

        subgraph BIZ["业务编排层 · 故事引擎"]
            GEN["generator.py<br/>世界观 / 定位 / 立场"]
            STORY["story.py<br/>角色 / NPC / 剧情生成"]
            PROMPTS["prompts.py<br/>Prompt 契约模板"]
        end

        subgraph STATE["状态层 · 游戏状态"]
            STATE_CONST["state.py<br/>步骤常量"]
            STATE_MGR["state_manager.py<br/>初始化 / 更新"]
            STATE_SCHEMA["state_schema.py<br/>GameState 类型"]
        end

        subgraph AI["AI 网关层 · LLM 接入"]
            LLM["llm.py<br/>API 调用 / 安全封装"]
            FIXER["json_fixer.py<br/>JSON 提取与修复"]
        end

        subgraph PERSIST["持久化层 · 存档"]
            UTILS["utils.py<br/>save / load"]
        end
    end

    %% ========== 外部 → 系统 ==========
    User -->|"启动 / 操作界面"| APP
    User -->|"加载二周目存档"| APP

    %% ========== 系统内部流转 ==========
    APP -->|"读取 / 更新 step"| STATE_MGR
    APP -->|"触发随机设定"| GEN
    APP -->|"触发生成"| STORY
    APP -->|"保存 / 加载"| UTILS

    STATE_MGR --> STATE_CONST
    STATE_MGR --> STATE_SCHEMA

    GEN --> PROMPTS
    STORY --> PROMPTS
    STORY --> LLM
    GEN -.->|"可选 LLM 选世界观"| LLM

    LLM --> FIXER
    LLM -->|"chat.completions"| LLM_API
    LLM_API -->|"JSON 文本响应"| FIXER

    FIXER -->|"结构化结果"| STORY
    STORY -->|"character / npc / story"| APP

    UTILS -->|"读写"| FS
    FS -->|"恢复 world / character / story"| APP

    %% ========== 业务上下文关联 ==========
    CTX_DESC -.-> SYS

    %% ========== 样式 ==========
    classDef external fill:#e8f4fd,stroke:#1976d2,stroke-width:2px
    classDef ui fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef biz fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef state fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    classDef ai fill:#fce4ec,stroke:#c2185b,stroke-width:2px
    classDef persist fill:#efebe9,stroke:#5d4037,stroke-width:2px
    classDef ctx fill:#fafafa,stroke:#616161,stroke-dasharray:5 5

    class User,LLM_API,FS external
    class APP ui
    class GEN,STORY,PROMPTS biz
    class STATE_CONST,STATE_MGR,STATE_SCHEMA state
    class LLM,FIXER ai
    class UTILS persist
    class CTX_DESC ctx
```

# 传输格式总览
| 链路 | 格式 | 说明 |
|------|------|------|
| UI ↔ 业务层 | Python `dict`（类 JSON） | Streamlit `session_state.state`，内存态 |
| 业务层 ↔ LLM | **JSON 字符串** | Prompt 要求 LLM 仅返回 JSON；HTTP 体为 OpenAI 兼容 JSON |
| LLM 响应解析 | **JSON → Python dict** | `json_fixer.safe_parse()` 提取并修复 |
| 持久化 | **JSON 文件** | `data/save.json`，UTF-8 |

## 接口契约定义

### 游戏状态 `GameState`（内存，UI 层契约）

```typescript
// state_schema.py + app.py 实际字段
interface GameState {
  step: "world" | "role" | "alignment" | "character" | "story" | "end";
  world: string | null;
  role: string | null;
  alignment: string | null;
  character: Character | null;
  npc: NPC[] | null;          // app 初始化为 npc；运行中部分逻辑用 npcs
  story: StoryResult | null;
  continue?: 0 | 1;           // 0=首段剧情, 1=续写
  choice?: string | null;     // 用户选中的分支文案
  // 自定义角色输入（Step 4 临时字段）
  name?: string;
  appearance?: string;
  ability?: string;
  past?: string;
  npcs?: NPCInput[];          // 自定义 NPC 输入
}
```

---

### 核心实体 Schema

**Character**（LLM 输出 / 存档）

```json
{
  "name": "string",
  "appearance": "string",
  "occupation": "string",
  "ability": "string",
  "personality": "string"
}
```

**NPC**（LLM 输出数组元素）

```json
{
  "name": "string",
  "relation": "string",
  "personality": "string",
  "ability": "string",
  "past": "string"
}
```

**StoryResult**（剧情结果）

```json
{
  "story": "string",
  "choices": ["string", "string"]
}
```

**SaveFile**（`utils.save_game` / `load_game`）

```json
{
  "world": "string",
  "character": { /* Character */ },
  "npc": [ /* NPC[] */ ],
  "story": { /* StoryResult */ }
}
```

### 模块间函数契约

| 接口 | 输入 | 输出 | 模块 |
|------|------|------|------|
| `pick_world(mode)` | `"random"` | `string` | generator |
| `pick_role(mode)` | `"random"` | `string` | generator |
| `pick_alignment(mode)` | `"random"` | `string` | generator |
| `generate_character(state)` | `GameState`（含 world/role/alignment + 可选自定义字段） | `Character` | story |
| `generate_npc(state)` | `GameState`（含 `npcs[0..1]` 自定义输入） | `NPC[]` | story |
| `generate_story(state)` | `GameState`（world + character + npcs） | `StoryResult` | story |
| `generate_continue_story(state)` | `GameState`（+ choice + story.story） | `StoryResult` | story |
| `call_llm(prompt)` | `string` | `string`（原始 LLM 文本） | llm |
| `run_llm_safe(fn, prompt, schema?)` | prompt + 可选 schema | `dict \| list` | llm + json_fixer |
| `save_game(data)` | `SaveFile` | `void` | utils |
| `load_game()` | — | `SaveFile \| null` | utils |

---

### LLM HTTP 契约（`llm.py` → 智谱 API）

**Request** `POST /chat/completions`

```json
{
  "model": "glm-4.5-air",
  "messages": [
    { "role": "system", "content": "Return STRICT JSON only when requested." },
    { "role": "user", "content": "<CHARACTER_CONTRACT | NPC_CONTRACT | STORY_CONTRACT | ...>" }
  ],
  "temperature": 0.8
}
```

**Response**（OpenAI 兼容）

```json
{
  "choices": [{
    "message": {
      "content": "{\"name\":\"...\", ...}" 
    }
  }]
}
```

---

### Prompt 契约（LLM 侧 I/O）

#### `CHARACTER_CONTRACT`

| 方向 | 字段 |
|------|------|
| **Input** | `world`, `role`, `alignment`, `name`, `ability`, `past`, `appearance` |
| **Output** | `Character` JSON 对象 |

#### `NPC_CONTRACT`

| 方向 | 字段 |
|------|------|
| **Input** | `world`, `name1/2`, `relation1/2`, `ability1/2`, `past1/2` |
| **Output** | `NPC[]` JSON 数组（长度 2） |

#### `STORY_CONTRACT`

| 方向 | 字段 |
|------|------|
| **Input** | `world`, `character_json`, `npc_json` |
| **Output** | `StoryResult` |

#### `STORY_CONTINUE_CONTRACT`

| 方向 | 字段 |
|------|------|
| **Input** | `world`, `character_json`, `npc_json`, `choice`, `story` |
| **Output** | `StoryResult` |

#### `WORLD_CONTRACT`（可选 LLM 路径）

| 方向 | 字段 |
|------|------|
| **Output** | `{ "world": string, "reason": string }` |

---

### JSON 解析契约（`json_fixer.safe_parse`）

```
raw_text (string)
  → extract_json_string()   // 去 markdown，截取 { ... } 或 [ ... ]
  → parse_json_loose()      // json.loads → ast.literal_eval 降级
  → normalize_*()           // schema = world | character | npc 时补默认值
  → dict | list
```

当前 `story.py` 调用均为 `schema="generic"`，规范化函数已定义但未在生成链路中启用。

---

## 完整数据流转时序图

```mermaid
sequenceDiagram
    autonumber
    actor User as 玩家
    participant UI as app.py<br/>(Streamlit UI)
    participant State as session_state.state<br/>(GameState dict)
    participant Gen as generator.py
    participant Story as story.py
    participant Prompt as prompts.py
    participant LLM as llm.py
    participant Fix as json_fixer.py
    participant API as 智谱 GLM API
    participant FS as data/save.json

    Note over User,FS: ═══ 阶段 A：初始化 ═══
    User->>UI: 打开应用
    UI->>State: 初始化 GameState<br/>{step:"world", world:null, ...}

    Note over User,FS: ═══ 阶段 B：世界观 / 定位 / 立场（无 LLM）═══
    User->>UI: 选择「西方奇幻」
    UI->>Gen: pick_world("random") 或硬编码
    Gen-->>UI: world = "西方奇幻"
    UI->>State: {world, step:"role"}
    UI-->>User: 渲染 Step 2

    User->>UI: 生成定位 / 自定义定位
    UI->>Gen: pick_role("random")
    Gen-->>State: role = "救赎型"
    UI->>State: step = "alignment"

    User->>UI: 生成立场 / 自定义立场
    UI->>Gen: pick_alignment("random")
    Gen-->>State: alignment = "善意中立"
    UI->>State: step = "character"

    Note over User,FS: ═══ 阶段 C：角色 + NPC 生成（LLM × 2）═══
    User->>UI: 点击「生成角色 + NPC」
    UI->>State: continue=0, choice=null

    rect rgb(255, 243, 224)
        Note right of Story: 契约 1 — CHARACTER_CONTRACT
        UI->>Story: generate_character(state)
        Story->>Prompt: CHARACTER_CONTRACT.format(<br/>world, role, alignment,<br/>name, ability, past, appearance)
        Prompt-->>Story: prompt (string)
        Story->>LLM: run_llm_safe(call_llm, prompt)
        LLM->>API: POST /chat/completions<br/>{model, messages, temperature}
        API-->>LLM: choices[0].message.content (raw JSON string)
        LLM->>Fix: safe_parse(raw, schema="generic")
        Fix-->>LLM: Character dict
        LLM-->>Story: Character
        Story-->>State: state.character = Character
    end

    rect rgb(243, 229, 245)
        Note right of Story: 契约 2 — NPC_CONTRACT
        UI->>Story: generate_npc(state)
        Story->>Prompt: NPC_CONTRACT.format(<br/>world, name1..past2)
        Prompt-->>Story: prompt (string)
        Story->>LLM: run_llm_safe(call_llm, prompt)
        LLM->>API: POST /chat/completions
        API-->>LLM: raw JSON array string
        LLM->>Fix: safe_parse(raw) → NPC[]
        Fix-->>Story: NPC[]
        Story-->>State: state.npc / npcs = NPC[]
        UI->>State: step = "story"
    end

    Note over User,FS: ═══ 阶段 D：首段剧情生成（LLM × 1）═══
    User->>UI: 点击「生成剧情」
    rect rgb(232, 245, 233)
        Note right of Story: 契约 3 — STORY_CONTRACT
        UI->>Story: generate_story(state)
        Story->>Story: json.dumps(character, npcs)
        Story->>Prompt: STORY_CONTRACT.format(<br/>world, character_json, npc_json)
        Story->>LLM: run_llm_safe(call_llm, prompt)
        LLM->>API: POST /chat/completions
        API-->>LLM: raw JSON string
        LLM->>Fix: safe_parse(raw)
        Fix-->>Story: {story, choices[2]}
        Story-->>State: state.story = StoryResult
        UI->>State: step = "end"
        UI-->>User: 展示 story + choices[0/1]
    end

    Note over User,FS: ═══ 阶段 E：分支续写（LLM × 1，循环）═══
    User->>UI: 点击 choices[0]
    UI->>State: continue=1, choice=choices[0], step="story"
    User->>UI: 点击「生成剧情」
    rect rgb(252, 228, 236)
        Note right of Story: 契约 4 — STORY_CONTINUE_CONTRACT
        UI->>Story: generate_continue_story(state)
        Story->>Prompt: STORY_CONTINUE_CONTRACT.format(<br/>world, character_json, npc_json,<br/>choice, story)
        Story->>LLM: run_llm_safe(call_llm, prompt)
        LLM->>API: POST /chat/completions
        API-->>LLM: raw JSON string
        LLM->>Fix: safe_parse(raw)
        Fix-->>State: 新 StoryResult
        UI->>State: step = "end"
        UI-->>User: 展示续写剧情 + 新 choices
    end

    Note over User,FS: ═══ 阶段 F：存档持久化 ═══
    User->>UI: 点击「保存存档点」
    UI->>UI: 组装 SaveFile<br/>{world, character, npc, story}
    UI->>FS: save_game(data)<br/>json.dump(UTF-8, indent=2)
    FS-->>UI: 写入成功
    UI-->>User: 「已保存」

    Note over User,FS: ═══ 阶段 G：二周目加载 ═══
    User->>UI: 侧边栏「加载存档」
    UI->>FS: load_game()
    FS-->>UI: SaveFile JSON
    UI->>State: 恢复 world/character/npc/story<br/>step="end", continue=1
    UI-->>User: 展示已有剧情，进入续写循环（→ 阶段 E）
```

---

## 数据形态变换链（汇总）

```mermaid
sequenceDiagram
    participant Raw as LLM 原始文本
    participant Ext as extract_json_string
    participant Parse as parse_json_loose
    participant Norm as normalize_*
    participant App as app.py 渲染

    Raw->>Ext: "```json\n{...}\n```" 或纯文本
    Ext->>Parse: 截取 JSON 子串
    Parse->>Parse: json.loads() 失败则 ast.literal_eval()
    Parse->>Norm: dict / list（schema 指定时）
    Norm->>App: 类型安全的 Python 对象
    App->>App: st.write(story["story"])<br/>st.button(choices[i])
```
# 各模块职责

## 分层总览

```mermaid
graph TB
    subgraph L1["L1 表现与编排"]
        APP["app.py"]
    end
    subgraph L2["L2 业务生成"]
        STORY["story.py"]
        GEN["generator.py"]
    end
    subgraph L3["L3 契约定义"]
        PROMPTS["prompts.py"]
        SCHEMA["state_schema.py"]
        STATE["state.py"]
    end
    subgraph L4["L4 AI 接入"]
        LLM["llm.py"]
        FIXER["json_fixer.py"]
    end
    subgraph L5["L5 状态管理"]
        SM["state_manager.py"]
    end
    subgraph L6["L6 持久化"]
        UTILS["utils.py"]
        SAVE["data/save.json"]
    end
    subgraph EXT["外部依赖"]
        ST["Streamlit Runtime"]
        API["智谱 GLM API"]
        ENV[".env / LLM_API_KEY"]
    end

    APP --> STORY & GEN & UTILS & SM
    STORY --> PROMPTS & LLM
    GEN --> PROMPTS & LLM
    LLM --> FIXER & API & ENV
    UTILS --> SAVE
    APP --> ST
    SM --> SCHEMA & STATE
```

## L1 表现与编排层

### 1. `app.py` — 应用入口与流程编排器

**核心职责**

| 职责 | 具体行为 |
|------|----------|
| 用户界面渲染 | 按 `state["step"]` 条件分支渲染 6 个步骤页面 |
| 用户事件处理 | 按钮点击、文本输入、侧边栏操作 |
| 流程状态机驱动 | 修改 `step`，调用 `st.rerun()` 推进流程 |
| 会话状态持有 | 在 `st.session_state.state` 中维护运行时 GameState |
| 业务调用编排 | 按步骤调用 `generator.*` / `story.*` / `utils.*` |
| 二周目入口 | 侧边栏加载存档，跳过前置步骤直接进入 `STATE_END` |

**明确不负责**

- 不构造 LLM Prompt（交给 `prompts.py` + `story.py`）
- 不调用 HTTP / 不解析 JSON（交给 `llm.py` + `json_fixer.py`）
- 不定义数据类型 Schema（交给 `state_schema.py`）
- 不封装文件 I/O 细节（交给 `utils.py`）

**输入 / 输出**

```
输入：用户交互事件、session_state、load_game() 返回值
输出：UI 渲染、更新后的 state、save_game() 调用参数
```

**边界原则**

> `app.py` 是**唯一感知 Streamlit API 的模块**。其他模块不应 import `streamlit`。

## L2 业务生成层

### 2. `story.py` — 故事内容生成服务

**核心职责**

| 职责 | 具体行为 |
|------|----------|
| 角色生成 | `generate_character(state)` → 调用 LLM 产出 Character |
| NPC 生成 | `generate_npc(state)` → 调用 LLM 产出 NPC 数组 |
| 首段剧情 | `generate_story(state)` → 产出 `{story, choices}` |
| 分支续写 | `generate_continue_story(state)` → 基于 choice 续写 |
| Prompt 组装 | 从 state 提取字段，`json.dumps` 序列化后填入模板 |
| LLM 调用封装 | 统一通过 `run_llm_safe(call_llm, prompt)` 获取结构化结果 |

**明确不负责**

- 不决定 UI 步骤流转（`step` 由 `app.py` 管理）
- 不定义 Prompt 文案（从 `prompts.py` 读取）
- 不处理 HTTP 连接（交给 `llm.py`）
- 不持久化数据（交给 `utils.py`）
- 不做随机池选择（交给 `generator.py`）

**输入 / 输出**

```
输入：GameState 子集（world, role, alignment, character, npcs, choice, story）
输出：Character | NPC[] | StoryResult（Python dict）
```

**边界原则**

> `story.py` 是**唯一负责「内容生成业务语义」的模块**。它知道「生成什么」，但不知道「如何展示」和「如何连网」。

### 3. `generator.py` — 轻量随机设定服务

**核心职责**

| 职责 | 具体行为 |
|------|----------|
| 世界观选择 | `pick_world(mode)` — 默认从 `WORLD_POOL` 随机 |
| 主角定位 | `pick_role(mode)` — 从 `ROLE_POOL` 随机 |
| 主角立场 | `pick_alignment(mode)` — 从 `ALIGNMENT_POOL` 随机 |
| 常量池维护 | 维护 5 种世界观、4 种定位、4 种立场 |

**明确不负责**

- 不渲染 UI（`app.py` 也硬编码了部分世界观按钮，存在重复）
- 不生成角色/剧情（交给 `story.py`）
- 不管理 session state

**输入 / 输出**

```
输入：mode = "random"（world 还支持 LLM 路径，但 app.py 未调用）
输出：string（单个设定值）
```

**边界原则**

> `generator.py` 只产出**单个字符串设定值**，不涉及结构化对象或 LLM 复杂链路。

## L3 契约与类型定义层

### 4. `prompts.py` — Prompt 契约库（纯数据）

**核心职责**

| 职责 | 具体行为 |
|------|----------|
| 定义 LLM 输入输出契约 | 6 个 `*_CONTRACT` 模板字符串 |
| 声明 JSON Schema | 每个模板内嵌 Output 字段结构 |
| 声明业务规则 | 如「不修改 character」「必须中文」「严格连续性」 |

**包含的契约**

| 模板 | 用途 | Output Schema |
|------|------|---------------|
| `WORLD_CONTRACT` | 世界观生成 | `{world, reason}` |
| `CHARACTER_CONTRACT` | 角色生成 | Character 5 字段 |
| `NPC_CONTRACT` | NPC 生成 | `NPC[]` 数组 |
| `STORY_CONTRACT` | 首段剧情 | `{story, choices[2]}` |
| `STORY_CONTINUE_CONTRACT` | 分支续写 | `{story, choices[2]}` |
| `CARD_PROMPT` | 角色卡总结 | JSON（未启用） |

**明确不负责**

- 不含任何逻辑代码（无函数、无 import）
- 不执行 `.format()`（由调用方负责）
- 不校验 LLM 返回是否符合 Schema

**边界原则**

> `prompts.py` 是**纯声明式契约文件**。修改 Prompt 不应影响 Python 控制流。

---

### 5. `state.py` — 流程步骤常量

**核心职责**

- 定义 6 个步骤常量：`STATE_WORLD` → `STATE_END`
- 作为状态机枚举值，避免魔法字符串散落

**明确不负责**

- 不持有运行时数据
- 不执行状态转换逻辑

**边界原则**

> 仅 6 行常量，是**状态机枚举的唯一来源**。`app.py` 和 `state_manager.py` 应引用此处，不应硬编码 `"world"` 等字符串。

---

### 6. `state_schema.py` — 静态类型契约

**核心职责**

| 类型 | 字段 |
|------|------|
| `Character` | name, appearance, occupation, ability, personality |
| `NPC` | name, relation, personality |
| `GameState` | step, world, role, alignment, character, npc, story |

**明确不负责**

- 不做运行时校验（TypedDict 仅用于静态类型检查）
- 不被 `app.py` 直接使用（实际 state 是 loose dict）

**边界原则**

> 这是**文档化类型契约**，描述「理想数据结构」。实际运行时 `app.py` 的 dict 字段比 Schema 更多（`continue`, `choice`, `npcs` 等），存在**Schema 与实现漂移**。

---

## L4 AI 接入层

### 7. `llm.py` — LLM 网关

**核心职责**

| 职责 | 具体行为 |
|------|----------|
| API 客户端初始化 | OpenAI SDK + 智谱 base_url + `.env` 密钥 |
| 原始调用 | `call_llm(prompt)` → 返回 `message.content` 字符串 |
| 安全调用封装 | `run_llm_safe(fn, prompt, schema)` → 调用 + 解析一体化 |

**明确不负责**

- 不组装 Prompt（调用方传入完整 prompt）
- 不解析 JSON（委托 `json_fixer.safe_parse`）
- 不做重试 / 超时 / 流式 / 错误分类
- 不缓存响应

**输入 / 输出**

```
call_llm 输入：prompt string
call_llm 输出：raw text string

run_llm_safe 输入：call_fn, prompt, schema?
run_llm_safe 输出：dict | list | None
```

**边界原则**

> `llm.py` 是**唯一允许 import `openai` 和读取 `LLM_API_KEY` 的模块**。更换模型供应商只需改此文件。

### 8. `json_fixer.py` — LLM 输出解析器

**核心职责**

| 阶段 | 函数 | 行为 |
|------|------|------|
| 提取 | `extract_json_string()` | 去 markdown 代码块，截取 `{...}` |
| 解析 | `parse_json_loose()` | `json.loads` → 失败则 `ast.literal_eval` |
| 修复 | `fix_json()` | 提取 + 解析串联 |
| 规范化 | `normalize_world/character/npc()` | 补缺失字段默认值 |
| 入口 | `safe_parse(text, schema)` | 按 schema 类型选择规范化策略 |

**明确不负责**

- 不发起网络请求
- 不理解业务语义（不知道 Character 和 NPC 的区别，除非指定 schema）
- 不保证 100% 修复（解析失败返回 `None`，上游无处理）

**边界原则**

> 这是**纯函数式文本处理模块**，输入任意 LLM 文本，输出 Python 数据结构。与业务无关，可独立测试。

## L6 持久化层

### 10. `utils.py` — 存档读写服务

**核心职责**

| 函数 | 行为 |
|------|------|
| `save_game(data)` | 将 dict 序列化为 JSON 写入 `data/save.json` |
| `load_game()` | 读取 JSON 文件，不存在或解析失败返回 `None` |

**明确不负责**

- 不校验 SaveFile 结构完整性
- 不管理存档版本 / 多存档槽
- 不加密 / 不压缩
- 不知道 GameState 全量字段（只存 `{world, character, npc, story}` 子集）

**输入 / 输出**

```
save_game 输入：SaveFile dict
load_game 输出：SaveFile dict | None
```

**边界原则**

> `utils.py` 是**唯一允许直接文件 I/O 的模块**。路径常量 `SAVE_PATH` 封装在此。


# 启动项目
## 创建虚拟环境
``` 
python -m venv venv 
```
## 进入虚拟环境
``` 
venv\Script\activate
```
## 安装依赖
```
pip install -r requirements.txt
```
## 启动项目
```
streamlit run app.py
```

