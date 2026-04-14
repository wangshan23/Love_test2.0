# 安装依赖：pip install streamlit
import streamlit as st
import math
import random
from datetime import datetime

# --------------------------
# 1. 页面配置与样式
# --------------------------
st.set_page_config(
    page_title="恋爱人格测试 | 心理学专业版",
    page_icon="💘",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 高级CSS样式
st.markdown("""
<style>
    .stApp {
        max-width: 850px;
        margin: 0 auto;
    }
    .question-card {
        background: linear-gradient(135deg, #fff5f5 0%, #fff0f0 100%);
        padding: 1.2rem;
        border-radius: 20px;
        margin-bottom: 1.2rem;
        border-left: 6px solid #ff6b6b;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        transition: all 0.3s ease;
    }
    .question-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(255,107,107,0.15);
    }
    .result-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 24px;
        color: white;
        text-align: center;
        margin: 1rem 0;
        animation: fadeIn 0.8s ease;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .dimension-bar {
        background-color: rgba(0,0,0,0.1);
        border-radius: 10px;
        height: 10px;
        margin: 5px 0;
        overflow: hidden;
    }
    .dimension-fill {
        border-radius: 10px;
        height: 10px;
        transition: width 1s ease;
        animation: slideIn 0.8s ease;
    }
    @keyframes slideIn {
        from { width: 0; }
    }
    .stButton > button {
        background: linear-gradient(135deg, #ff6b6b 0%, #ff8e53 100%);
        color: white;
        font-size: 1.2rem;
        padding: 0.6rem 2rem;
        border-radius: 40px;
        border: none;
        width: 100%;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 5px 20px rgba(255,107,107,0.4);
        color: white;
    }
    .analysis-box {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 1.2rem;
        border-radius: 16px;
        margin-top: 1rem;
        border-left: 4px solid #ff6b6b;
    }
    .badge {
        display: inline-block;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.2rem;
    }
    footer {
        text-align: center;
        font-size: 0.8rem;
        color: #aaa;
        margin-top: 2rem;
    }
    .progress-text {
        text-align: center;
        font-size: 0.9rem;
        color: #ff6b6b;
        margin-bottom: 0.5rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------
# 2. 题目数据（35题，心理学投射题）
# --------------------------
QUESTIONS = [
    "💕 你和喜欢的人刚认识不久，聊天频率更接近？",
    "🎀 约会前一天晚上，你通常的状态是？",
    "⏰ 对方临时有事改时间，你第一反应是？",
    "🏠 恋爱一段时间后，你更希望相处模式是？",
    "📱 对方发了一条你不太懂的朋友圈，你会？",
    "💬 吵架后冷静下来，你更倾向于？",
    "🎁 你更喜欢的礼物类型是？",
    "😔 当你情绪低落时，更希望对方？",
    "📍 你对“报备行程”这件事的看法是？",
    "📡 两个人长期不见面，你的状态会是？",
    "👥 朋友约你，你正在和对方聊天，你会？",
    "📝 对方忘记了一件你提过的小事，你会？",
    "💞 你更认同哪一种亲密关系逻辑？",
    "🗺️ 约会地点你更倾向由谁决定？",
    "👀 看到对方和异性正常互动，你内心是？",
    "📸 你对恋爱记录（照片、聊天记录）的态度？",
    "🌊 关系进入稳定期，你会更？",
    "🫂 对方表达脆弱时，你通常会？",
    "🔮 你内心对“未来”的规划里，伴侣是？",
    "🫶 如果对方对你太黏，你会？",
    "🤝 你表达关心的方式更接近？",
    "✨ 你对暧昧阶段的感受是？",
    "🍂 感情变淡时，你第一反应是？",
    "⚠️ 你更不能接受伴侣哪一类行为？",
    "🛡️ 你内心安全感主要来自？",
    "🌟 遇到更好的人出现，你更可能？",
    "🎯 你在感情里的决策风格更像？",
    "⚖️ 你对“付出与回报”的看法是？",
    "🎭 你希望自己在关系里的角色是？",
    "🔍 当你发现对方有所隐瞒时，你会？",
    "🎉 你对仪式感（节日、纪念日）的态度？",
    "🌈 你更向往的亲密关系氛围是？",
    "💼 恋爱影响到工作/学习时，你会？",
    "🔄 你对“复合”这件事的态度是？",
    "💖 如果用一个词形容你理想的爱情，你选？"
]

OPTIONS = [
    ["A：想到什么就自然分享，不刻意等", "B：偶尔分享日常，节奏比较平稳", "C：多数等对方发起，自己不太主动",
     "D：想起来就聊，想不起来也无所谓"],
    ["A：会小小期待，但不会过度准备", "B：按正常节奏出门，不特意安排", "C：有点紧张，会提前想好话题",
     "D：不太在意，到时候看情况就行"],
    ["A：理解，每个人都有突发情况", "B：有点失落，但很快调整", "C：会默默觉得对方不够重视", "D：无所谓，改就改吧"],
    ["A：舒服自然，不用刻意维持", "B：有各自生活，但彼此惦记", "C：经常见面，保持亲密感", "D：轻松自在，互不打扰太多"],
    ["A：心里略好奇，但不会追问", "B：如果在意会温和问一句", "C：会多想，忍不住猜测原因", "D：不太关注，没什么感觉"],
    ["A：主动沟通，把事情说开", "B：等气氛缓和再慢慢聊", "C：希望对方先来找自己", "D：让事情自然过去，不翻旧账"],
    ["A：实用、贴心、符合需求", "B：有心意、小仪式感即可", "C：惊喜感强、浪漫用心", "D：无所谓，对方送什么都好"],
    ["A：安静陪着，不用多说", "B：轻轻安慰，给一点鼓励", "C：认真倾听，帮你梳理情绪", "D：让你自己待一会儿就好"],
    ["A：自愿分享就好，不必强制", "B：重要事情说一声比较安心", "C：希望能保持一定频率互通", "D：不需要，彼此信任最重要"],
    ["A：会想念，但生活依旧稳定", "B：有点不习惯，但能接受", "C：会明显不安，希望尽快见面", "D：影响不大，照常过自己"],
    ["A：跟对方说一声再去", "B：看情况，哪边重要先哪边", "C：优先陪对方，朋友延后", "D：直接去见朋友，事后说"],
    ["A：觉得正常，没人能记住所有", "B：轻微失落，但不会计较", "C：会在意，觉得不够用心", "D：完全不在意，小事而已"],
    ["A：亲密是自然流露，不是任务", "B：彼此尊重边界，也彼此靠近", "C：越亲密越安心，越在乎越紧", "D：关系越简单、越轻松越好"],
    ["A：一起商量，互相迁就", "B：谁有空谁安排，不挑剔", "C：自己稍微规划一下", "D：对方决定，自己配合就行"],
    ["A：信任对方，不会多想", "B：略微在意，但能理解", "C：会不舒服，希望保持距离", "D：无所谓，社交本来就正常"],
    ["A：偶尔留存，顺其自然", "B：重要时刻会保存纪念", "C：喜欢收集，觉得很珍贵", "D：不太在意，有或没有都行"],
    ["A：放松做自己，不刻意表演", "B：依旧保持礼貌与分寸", "C：更依赖，更需要陪伴", "D：更独立，专注自己生活"],
    ["A：温柔安抚，给予支持", "B：认真倾听，适度回应", "C：非常在意，想全力保护", "D：陪伴即可，不过度介入"],
    ["A：重要伙伴，但不是全部", "B：一起同行，互相成就", "C：精神支柱，占很重分量", "D：生活加分项，非必需品"],
    ["A：温暖但保持适度距离", "B：接受，但偶尔会累", "C：很享受，觉得被在乎", "D：会想躲开，需要空间"],
    ["A：默默行动，细节里体现", "B：语言安慰，温柔陪伴", "C：主动照顾，事事上心", "D：不过度干涉，尊重对方"],
    ["A：自然试探，舒服最重要", "B：有点心动，但保持理性", "C：容易投入，情绪被牵动", "D：不太喜欢，觉得效率低"],
    ["A：尝试沟通，看看问题在哪", "B：接受平淡，细水长流", "C：焦虑不安，想找回热情", "D：顺其自然，不强留"],
    ["A：不尊重边界、过度控制", "B：忽冷忽热、情绪不稳定", "C：敷衍了事、不用心", "D：过于依赖、失去自我"],
    ["A：彼此稳定、可靠的行为", "B：持续的尊重与坦诚", "C：高频的关注与回应", "D：自由空间与互不束缚"],
    ["A：心动正常，但会守住当下", "B：保持距离，不越界", "C：不易被外界轻易影响", "D：会悄悄比较，但不轻易变"],
    ["A：理性优先，兼顾情绪", "B：平衡感受与现实", "C：情绪优先，更在意内心", "D：随缘简单，不想太累"],
    ["A：真心不必计较，但要双向", "B：适度付出，不自我感动", "C：愿意多付出，只求真心", "D：不想太累，平等最简单"],
    ["A：稳定可靠的同行者", "B：温柔体贴的陪伴者", "C：深情投入的守护者", "D：轻松自在的独立者"],
    ["A：坦诚沟通，了解原因", "B：观察一段时间再决定", "C：受伤且安全感下降", "D：只要不影响就不在意"],
    ["A：有心就行，不必隆重", "B：偶尔过一下增加氛围", "C：很在意，觉得代表重视", "D：无所谓，不过也没关系"],
    ["A：安稳、踏实、不折腾", "B：温暖、轻松、互相理解", "C：甜蜜、亲密、深度连接", "D：自由、独立、互不拖累"],
    ["A：尽量平衡，不偏向任何一方", "B：优先现实，感情稳步来", "C：容易被感情牵动状态", "D：保持距离，避免影响自己"],
    ["A：谨慎，看问题是否真解决", "B：不太倾向，过去就过去", "C：若深爱会愿意再试", "D：没必要，向前看更重要"],
    ["A：安稳", "B：舒服", "C：深刻", "D：自由"]
]

# --------------------------
# 3. 维度映射（完整修复版）
# D1=依赖度 D2=浪漫值 D3=掌控欲 D4=忠诚度
# --------------------------
DIMENSION_MAPPING = [
    {"A": {"D1": 7, "D2": 5, "D3": 6, "D4": 7}, "B": {"D1": 5, "D2": 5, "D3": 5, "D4": 7},
     "C": {"D1": 8, "D2": 4, "D3": 3, "D4": 6}, "D": {"D1": 2, "D2": 3, "D3": 2, "D4": 5}},
    {"A": {"D1": 6, "D2": 7, "D3": 5, "D4": 6}, "B": {"D1": 4, "D2": 4, "D3": 5, "D4": 6},
     "C": {"D1": 8, "D2": 6, "D3": 4, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 4, "D2": 5, "D3": 5, "D4": 8}, "B": {"D1": 6, "D2": 6, "D3": 4, "D4": 7},
     "C": {"D1": 9, "D2": 5, "D3": 6, "D4": 6}, "D": {"D1": 2, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 5, "D2": 6, "D3": 5, "D4": 8}, "B": {"D1": 6, "D2": 5, "D3": 5, "D4": 8},
     "C": {"D1": 9, "D2": 6, "D3": 4, "D4": 7}, "D": {"D1": 2, "D2": 4, "D3": 6, "D4": 5}},
    {"A": {"D1": 4, "D2": 5, "D3": 4, "D4": 7}, "B": {"D1": 6, "D2": 5, "D3": 5, "D4": 8},
     "C": {"D1": 9, "D2": 5, "D3": 6, "D4": 6}, "D": {"D1": 2, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 5, "D2": 5, "D3": 7, "D4": 8}, "B": {"D1": 6, "D2": 5, "D3": 5, "D4": 8},
     "C": {"D1": 8, "D2": 4, "D3": 3, "D4": 6}, "D": {"D1": 3, "D2": 3, "D3": 4, "D4": 5}},
    {"A": {"D1": 5, "D2": 4, "D3": 5, "D4": 7}, "B": {"D1": 6, "D2": 7, "D3": 5, "D4": 8},
     "C": {"D1": 6, "D2": 9, "D3": 6, "D4": 7}, "D": {"D1": 3, "D2": 2, "D3": 3, "D4": 5}},
    {"A": {"D1": 6, "D2": 5, "D3": 4, "D4": 8}, "B": {"D1": 7, "D2": 6, "D3": 5, "D4": 8},
     "C": {"D1": 9, "D2": 6, "D3": 5, "D4": 7}, "D": {"D1": 3, "D2": 3, "D3": 6, "D4": 5}},
    {"A": {"D1": 5, "D2": 4, "D3": 5, "D4": 8}, "B": {"D1": 7, "D2": 5, "D3": 6, "D4": 8},
     "C": {"D1": 9, "D2": 5, "D3": 7, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 4, "D4": 6}},
    {"A": {"D1": 6, "D2": 5, "D3": 5, "D4": 8}, "B": {"D1": 7, "D2": 5, "D3": 4, "D4": 7},
     "C": {"D1": 10, "D2": 6, "D3": 5, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 5, "D4": 5}},
    {"A": {"D1": 7, "D2": 5, "D3": 5, "D4": 8}, "B": {"D1": 6, "D2": 6, "D3": 5, "D4": 7},
     "C": {"D1": 9, "D2": 5, "D3": 4, "D4": 8}, "D": {"D1": 3, "D2": 4, "D3": 6, "D4": 5}},
    {"A": {"D1": 4, "D2": 4, "D3": 4, "D4": 7}, "B": {"D1": 6, "D2": 6, "D3": 4, "D4": 8},
     "C": {"D1": 8, "D2": 7, "D3": 5, "D4": 6}, "D": {"D1": 2, "D2": 2, "D3": 3, "D4": 5}},
    {"A": {"D1": 5, "D2": 6, "D3": 5, "D4": 8}, "B": {"D1": 6, "D2": 5, "D3": 5, "D4": 9},
     "C": {"D1": 10, "D2": 6, "D3": 4, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 6, "D4": 5}},
    {"A": {"D1": 5, "D2": 6, "D3": 6, "D4": 8}, "B": {"D1": 4, "D2": 5, "D3": 4, "D4": 7},
     "C": {"D1": 5, "D2": 5, "D3": 8, "D4": 6}, "D": {"D1": 7, "D2": 4, "D3": 2, "D4": 6}},
    {"A": {"D1": 5, "D2": 4, "D3": 5, "D4": 9}, "B": {"D1": 6, "D2": 5, "D3": 4, "D4": 8},
     "C": {"D1": 8, "D2": 5, "D3": 6, "D4": 6}, "D": {"D1": 2, "D2": 6, "D3": 3, "D4": 5}},
    {"A": {"D1": 5, "D2": 6, "D3": 4, "D4": 7}, "B": {"D1": 6, "D2": 8, "D3": 5, "D4": 8},
     "C": {"D1": 7, "D2": 9, "D3": 5, "D4": 7}, "D": {"D1": 3, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 5, "D2": 5, "D3": 5, "D4": 8}, "B": {"D1": 6, "D2": 5, "D3": 4, "D4": 8},
     "C": {"D1": 9, "D2": 6, "D3": 4, "D4": 7}, "D": {"D1": 2, "D2": 4, "D3": 6, "D4": 6}},
    {"A": {"D1": 6, "D2": 5, "D3": 5, "D4": 9}, "B": {"D1": 7, "D2": 6, "D3": 4, "D4": 8},
     "C": {"D1": 8, "D2": 6, "D3": 5, "D4": 7}, "D": {"D1": 3, "D2": 4, "D3": 3, "D4": 6}},
    {"A": {"D1": 6, "D2": 5, "D3": 6, "D4": 9}, "B": {"D1": 5, "D2": 5, "D3": 5, "D4": 9},
     "C": {"D1": 10, "D2": 6, "D3": 5, "D4": 8}, "D": {"D1": 2, "D2": 3, "D3": 6, "D4": 5}},
    {"A": {"D1": 6, "D2": 5, "D3": 5, "D4": 8}, "B": {"D1": 7, "D2": 5, "D3": 4, "D4": 7},
     "C": {"D1": 10, "D2": 6, "D3": 4, "D4": 8}, "D": {"D1": 2, "D2": 3, "D3": 6, "D4": 5}},
    {"A": {"D1": 5, "D2": 5, "D3": 4, "D4": 9}, "B": {"D1": 7, "D2": 6, "D3": 5, "D4": 8},
     "C": {"D1": 8, "D2": 5, "D3": 7, "D4": 7}, "D": {"D1": 4, "D2": 4, "D3": 5, "D4": 6}},
    {"A": {"D1": 5, "D2": 7, "D3": 5, "D4": 6}, "B": {"D1": 6, "D2": 6, "D3": 4, "D4": 8},
     "C": {"D1": 8, "D2": 7, "D3": 4, "D4": 6}, "D": {"D1": 3, "D2": 3, "D3": 6, "D4": 7}},
    {"A": {"D1": 5, "D2": 5, "D3": 7, "D4": 9}, "B": {"D1": 6, "D2": 4, "D3": 4, "D4": 8},
     "C": {"D1": 9, "D2": 8, "D3": 5, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 3, "D2": 5, "D3": 9, "D4": 7}, "B": {"D1": 7, "D2": 6, "D3": 4, "D4": 6},
     "C": {"D1": 8, "D2": 7, "D3": 5, "D4": 5}, "D": {"D1": 9, "D2": 4, "D3": 3, "D4": 8}},
    {"A": {"D1": 5, "D2": 4, "D3": 6, "D4": 9}, "B": {"D1": 6, "D2": 5, "D3": 5, "D4": 10},
     "C": {"D1": 10, "D2": 5, "D3": 6, "D4": 8}, "D": {"D1": 2, "D2": 3, "D3": 4, "D4": 7}},
    {"A": {"D1": 5, "D2": 5, "D3": 5, "D4": 9}, "B": {"D1": 4, "D2": 4, "D3": 4, "D4": 9},
     "C": {"D1": 5, "D2": 5, "D3": 4, "D4": 10}, "D": {"D1": 4, "D2": 6, "D3": 5, "D4": 4}},
    {"A": {"D1": 4, "D2": 4, "D3": 7, "D4": 8}, "B": {"D1": 6, "D2": 5, "D3": 5, "D4": 8},
     "C": {"D1": 9, "D2": 7, "D3": 4, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 5, "D2": 5, "D3": 5, "D4": 10}, "B": {"D1": 4, "D2": 4, "D3": 4, "D4": 8},
     "C": {"D1": 9, "D2": 6, "D3": 4, "D4": 9}, "D": {"D1": 3, "D2": 3, "D3": 6, "D4": 6}},
    {"A": {"D1": 5, "D2": 5, "D3": 6, "D4": 9}, "B": {"D1": 7, "D2": 6, "D3": 4, "D4": 8},
     "C": {"D1": 9, "D2": 6, "D3": 5, "D4": 9}, "D": {"D1": 2, "D2": 4, "D3": 6, "D4": 6}},
    {"A": {"D1": 5, "D2": 5, "D3": 7, "D4": 9}, "B": {"D1": 6, "D2": 4, "D3": 5, "D4": 7},
     "C": {"D1": 10, "D2": 5, "D3": 6, "D4": 6}, "D": {"D1": 2, "D2": 3, "D3": 3, "D4": 5}},
    {"A": {"D1": 4, "D2": 5, "D3": 4, "D4": 8}, "B": {"D1": 6, "D2": 8, "D3": 5, "D4": 8},
     "C": {"D1": 7, "D2": 10, "D3": 5, "D4": 7}, "D": {"D1": 3, "D2": 2, "D3": 3, "D4": 6}},
    {"A": {"D1": 5, "D2": 4, "D3": 5, "D4": 9}, "B": {"D1": 6, "D2": 6, "D3": 5, "D4": 8},
     "C": {"D1": 9, "D2": 8, "D3": 4, "D4": 8}, "D": {"D1": 2, "D2": 3, "D3": 7, "D4": 5}},
    {"A": {"D1": 5, "D2": 5, "D3": 6, "D4": 8}, "B": {"D1": 3, "D2": 3, "D3": 8, "D4": 7},
     "C": {"D1": 8, "D2": 6, "D3": 4, "D4": 7}, "D": {"D1": 2, "D2": 3, "D3": 6, "D4": 6}},
    {"A": {"D1": 5, "D2": 5, "D3": 5, "D4": 9}, "B": {"D1": 4, "D2": 4, "D3": 4, "D4": 6},
     "C": {"D1": 9, "D2": 7, "D3": 4, "D4": 8}, "D": {"D1": 2, "D2": 3, "D3": 6, "D4": 5}},
    {"A": {"D1": 6, "D2": 4, "D3": 5, "D4": 9}, "B": {"D1": 5, "D2": 6, "D3": 5, "D4": 8},
     "C": {"D1": 9, "D2": 8, "D3": 4, "D4": 9}, "D": {"D1": 2, "D2": 3, "D3": 8, "D4": 5}}
]

# --------------------------
# --------------------------
# 4. 人格类型库（12种 + 高级分析 + 中国代表人物）
# --------------------------
PERSONALITY_TYPES = {
    1: {"name": "黏人粘墙型", "emoji": "🦥", "color": "#FF6B6B",
        "desc": "高度需要陪伴，习惯依赖对方，情绪容易被对方牵动，是很深情的依恋类型。",
        "analysis": "【依恋类型】焦虑型依恋｜【核心特质】高投入、高忠诚、高敏感。你在关系里追求极致的亲密与安全感，愿意为爱付出一切，但也容易因过度依赖而失去自我。",
        "strength": "真诚专一，情感丰富，能给伴侣强烈的被需要感。",
        "weakness": "容易患得患失，需要大量关注，可能给对方压力。",
        "advice": "培养独立兴趣，建立自己的社交圈，学会适度独处。",
        "match": "适合【大家长管家型】或【嘴硬心软型】，能给你稳定回应。",
        "famous": "典型代表：紫薇（还珠格格）、王语嫣（天龙八部）、花千骨",
        "love_score": 95},

    2: {"name": "恋爱脑上头型", "emoji": "🧠", "color": "#FF8E53",
        "desc": "一旦心动就全身心投入，把对方看得很重，情绪容易跟着对方走。",
        "analysis": "【依恋类型】焦虑型依恋｜【核心特质】高浪漫、高敏感、高投入。你渴望深度连接，愿意付出全部真心，但容易过度敏感、患得患失。",
        "strength": "热情浪漫，全身心投入，能让对方感受到被深爱。",
        "weakness": "容易失去理智，忽略自己的需求和边界。",
        "advice": "保留三分理智给自己，爱情不是人生的全部。",
        "match": "适合【清醒独立型】或【宁缺毋滥型】，帮你保持理性。",
        "famous": "典型代表：阿紫（天龙八部）、白素贞、甄嬛（前期）",
        "love_score": 98},

    3: {"name": "嘴硬心软型", "emoji": "😤", "color": "#4ECDC4",
        "desc": "外表冷静克制，内心非常柔软，嘴上不说，行动却很诚实。",
        "analysis": "【依恋类型】安全型偏回避｜【核心特质】高忠诚、中等依恋、高控制欲。你不擅长甜言蜜语，但责任感极强，是默默付出的守护者。",
        "strength": "可靠稳重，行动力强，关键时刻靠得住。",
        "weakness": "不擅表达情感，容易让对方误会你的真心。",
        "advice": "学会坦诚表达爱意，别让倔强赶走爱你的人。",
        "match": "适合【黏人粘墙型】或【精致浪漫型】，能读懂你的温柔。",
        "famous": "典型代表：白展堂（武林外传）、李寻欢、夜华（三生三世）",
        "love_score": 85},

    4: {"name": "摆烂躺平型", "emoji": "🛌", "color": "#95E77E",
        "desc": "不折腾、不矫情、不内耗，恋爱怎么轻松怎么来，佛系又稳定。",
        "analysis": "【依恋类型】安全型｜【核心特质】低焦虑、低浪漫、中等忠诚。你追求舒服自在，不爱吵架，情绪稳定，但容易让对方觉得不够热情。",
        "strength": "情绪稳定，不计较，能给伴侣轻松舒适的体验。",
        "weakness": "缺少浪漫细胞，可能让对方觉得被忽视。",
        "advice": "偶尔制造小惊喜，让感情保持温度。",
        "match": "适合【精致浪漫型】或【大家长管家型】，互补最舒服。",
        "famous": "典型代表：郭芙蓉（武林外传）、李大嘴、沙僧",
        "love_score": 70},

    5: {"name": "精致浪漫型", "emoji": "✨", "color": "#FFB347",
        "desc": "注重仪式感、氛围感、情绪价值，希望恋爱是美好且精致的。",
        "analysis": "【依恋类型】安全型偏高浪漫｜【核心特质】极高浪漫需求、中等依恋。你擅长经营感情，追求美感与体验，对情绪价值要求高。",
        "strength": "懂得制造浪漫，让恋爱充满惊喜和仪式感。",
        "weakness": "容易期待过高，失望时落差大。",
        "advice": "接受平淡也是爱情的一部分，别让仪式感成为负担。",
        "match": "适合【摆烂躺平型】或【嘴硬心软型】，互补中见火花。",
        "famous": "典型代表：小燕子（还珠格格）、黄蓉、妲己",
        "love_score": 90},

    6: {"name": "大家长管家型", "emoji": "👨‍👩‍👧", "color": "#5D9B9B",
        "desc": "习惯照顾对方、安排生活、稳定输出安全感，像可靠的守护者。",
        "analysis": "【依恋类型】安全型｜【核心特质】高掌控、高忠诚、中等依恋。你成熟稳重、责任感极强，喜欢被需要，是关系里的定海神针。",
        "strength": "细心周到，能给对方极强的安全感和依靠。",
        "weakness": "容易过度操心，控制欲可能让对方窒息。",
        "advice": "学会放手，恋爱是平等关系，不是上下级。",
        "match": "适合【黏人粘墙型】或【恋爱脑上头型】，你需要被依赖。",
        "famous": "典型代表：佟湘玉（武林外传）、薛宝钗、苏大强（反面教材）",
        "love_score": 88},

    7: {"name": "单身爽翻型", "emoji": "🎉", "color": "#A78BFA",
        "desc": "独立自由至上，一个人过得很舒服，不太需要恋爱来证明什么。",
        "analysis": "【依恋类型】回避型｜【核心特质】低依恋、低浪漫、中等忠诚。你享受自我空间，不喜欢被束缚，恋爱随缘，一个人也精彩。",
        "strength": "独立自主，不依赖他人，活得潇洒自在。",
        "weakness": "可能错过美好的感情，被认为太过冷淡。",
        "advice": "保持开放心态，遇到对的人不妨试试。",
        "match": "适合【怕麻烦回避型】或【卷王搞事业型】，互相理解独立需求。",
        "famous": "典型代表：东方不败、哪吒、孙悟空（取经前）",
        "love_score": 50},

    8: {"name": "高冷寡王型", "emoji": "❄️", "color": "#94A3B8",
        "desc": "情绪稳定到冷淡，很难心动，对外界保持距离，内心很难进入。",
        "analysis": "【依恋类型】回避型｜【核心特质】极低依恋、低浪漫、中等忠诚。你防御心强，不轻易投入，像一座冰山，等待真正懂你的人。",
        "strength": "情绪稳定，不易受外界干扰，专注自我。",
        "weakness": "难以建立亲密关系，可能孤独终老。",
        "advice": "适当打开心扉，感情世界也有美好风景。",
        "match": "适合【卷王搞事业型】或【单身爽翻型】，互不打扰。",
        "famous": "典型代表：小龙女（神雕侠侣）、蓝忘机（陈情令）、林黛玉（前期）",
        "love_score": 35},

    9: {"name": "卷王搞事业型", "emoji": "📈", "color": "#F472B6",
        "desc": "现实优先、目标清晰，恋爱是生活加分项，不是必需品。",
        "analysis": "【依恋类型】回避型｜【核心特质】低依恋、高掌控、中等忠诚。你理性务实，专注自我成长，不喜欢感情拖累节奏。",
        "strength": "目标明确，执行力强，事业有成。",
        "weakness": "容易忽略感情，被认为太过功利。",
        "advice": "平衡事业与爱情，两者可以兼得。",
        "match": "适合【高冷寡王型】或【单身爽翻型】，一起搞事业。",
        "famous": "典型代表：安迪（欢乐颂）、杜拉拉、范闲（庆余年）",
        "love_score": 40},

    10: {"name": "怕麻烦回避型", "emoji": "🏃", "color": "#6B7280",
         "desc": "害怕冲突、害怕复杂、害怕内耗，能简单就简单，不想太累。",
         "analysis": "【依恋类型】回避型｜【核心特质】低依恋、低浪漫、中等忠诚。你追求轻松无压力，遇到矛盾会本能逃避，喜欢简单的关系。",
         "strength": "不纠缠、不内耗，相处轻松愉快。",
         "weakness": "遇到问题容易逃避，缺乏解决冲突的能力。",
         "advice": "学着面对问题，逃避不能解决根本矛盾。",
         "match": "适合【单身爽翻型】或【摆烂躺平型】，一起佛系。",
         "famous": "典型代表：韦小宝、猪八戒、济公",
         "love_score": 55},

    11: {"name": "宁缺毋滥挑剔型", "emoji": "👑", "color": "#8B5CF6",
         "desc": "标准清晰、眼光极高，不将就、不凑合，对感情非常认真。",
         "analysis": "【依恋类型】安全型｜【核心特质】高忠诚、中等依恋、高筛选。你不轻易开始，但一旦认定就会非常长久，是高质量恋爱的代表。",
         "strength": "眼光高，不轻易受伤，选择的对象质量高。",
         "weakness": "标准太高可能错过合适的人。",
         "advice": "适当降低期待，人无完人。",
         "match": "适合【恋爱脑上头型】或【精致浪漫型】，能打动你的高冷。",
         "famous": "典型代表：黛玉（前期）、西门吹雪、梅长苏",
         "love_score": 80},

    12: {"name": "海王养鱼型", "emoji": "🐟", "color": "#EC4899",
         "desc": "喜欢新鲜感、喜欢被喜欢，难以长期稳定，容易被外界吸引。",
         "analysis": "【依恋类型】恐惧型｜【核心特质】低忠诚、高浪漫、高掌控。你追求刺激与新鲜感，边界感弱，不容易安定，是情场高手。",
         "strength": "魅力四射，社交能力强，懂得讨人欢心。",
         "weakness": "难以长久，容易伤害真心人。",
         "advice": "认真对待感情，别让真心人寒心。",
         "match": "适合【海王养鱼型】，互不束缚，各取所需。",
         "famous": "典型代表：段正淳（天龙八部）、欧阳克、张无忌（优柔寡断版）",
         "love_score": 30}
}

# --------------------------
# 5. 计分核心函数
# --------------------------
def get_option_letter(ans):
    """从选项字符串中提取A/B/C/D"""
    if not ans:
        return None
    for letter in ["A", "B", "C", "D"]:
        if ans.startswith(letter):
            return letter
    return None


def calculate_dimensions(answers):
    """计算4个维度的平均分"""
    dims = {"D1": 0, "D2": 0, "D3": 0, "D4": 0}
    count = 0

    for i, ans in enumerate(answers):
        letter = get_option_letter(ans)
        if letter and i < len(DIMENSION_MAPPING):
            scores = DIMENSION_MAPPING[i].get(letter, {})
            for d in dims:
                dims[d] += scores.get(d, 0)
            count += 1

    if count > 0:
        for d in dims:
            dims[d] = round(dims[d] / count, 1)
    else:
        dims = {"D1": 5, "D2": 5, "D3": 5, "D4": 5}

    return dims


def match_personality_type(dimensions):
    """欧氏距离匹配最接近的人格类型"""
    # 12种人格的标准维度值
    type_templates = {
        1: {"D1": 8.5, "D2": 6.0, "D3": 4.5, "D4": 8.0},
        2: {"D1": 8.0, "D2": 7.5, "D3": 4.5, "D4": 7.5},
        3: {"D1": 6.5, "D2": 5.5, "D3": 7.0, "D4": 8.0},
        4: {"D1": 3.0, "D2": 3.0, "D3": 3.5, "D4": 5.5},
        5: {"D1": 6.0, "D2": 9.0, "D3": 5.5, "D4": 7.0},
        6: {"D1": 6.5, "D2": 4.5, "D3": 8.0, "D4": 8.0},
        7: {"D1": 2.5, "D2": 3.5, "D3": 6.0, "D4": 6.0},
        8: {"D1": 2.0, "D2": 2.5, "D3": 5.0, "D4": 6.5},
        9: {"D1": 2.5, "D2": 3.0, "D3": 8.0, "D4": 6.5},
        10: {"D1": 3.0, "D2": 3.0, "D3": 4.0, "D4": 6.5},
        11: {"D1": 5.5, "D2": 5.5, "D3": 5.5, "D4": 9.5},
        12: {"D1": 5.0, "D2": 7.0, "D3": 7.0, "D4": 3.0}
    }

    best_id = 2
    min_distance = float('inf')

    for tid, template in type_templates.items():
        distance = math.sqrt(
            (dimensions["D1"] - template["D1"]) ** 2 +
            (dimensions["D2"] - template["D2"]) ** 2 +
            (dimensions["D3"] - template["D3"]) ** 2 +
            (dimensions["D4"] - template["D4"]) ** 2
        )
        if distance < min_distance:
            min_distance = distance
            best_id = tid

    return best_id


def get_love_tips(dimensions):
    """根据维度得分生成恋爱建议"""
    tips = []
    if dimensions["D1"] > 7:
        tips.append("💡 你依赖度较高，建议培养独立爱好，给对方也给自己一些空间。")
    elif dimensions["D1"] < 3:
        tips.append("💡 你比较独立，可以适当表达需要，让对方感受到被需要。")

    if dimensions["D2"] > 7:
        tips.append("💡 你很注重浪漫，但记得接受平淡也是爱情的一部分。")
    elif dimensions["D2"] < 3:
        tips.append("💡 可以偶尔制造小惊喜，让感情保持温度。")

    if dimensions["D3"] > 7:
        tips.append("💡 你控制欲较强，学会放手，给对方自由。")
    elif dimensions["D3"] < 3:
        tips.append("💡 可以更主动一些，爱情需要双方共同经营。")

    if dimensions["D4"] > 8:
        tips.append("💡 你非常专一，但别让对方觉得压力太大。")
    elif dimensions["D4"] < 4:
        tips.append("💡 注意边界感，忠诚是长久关系的基础。")

    return tips


# --------------------------
# 6. 主界面
# --------------------------
st.title("💘 恋爱人格测试 · 心理学专业版")
st.caption("基于亲密关系心理学维度模型 · 科学测出你的恋爱模式")

with st.expander("📖 测试说明（必读）"):
    st.markdown("""
    ### 🎯 关于本测试
    本测试基于**亲密关系心理学**的四个核心维度设计：
    - **💕 依赖度**：你在感情中对陪伴的需求程度
    - **✨ 浪漫值**：你对仪式感和情绪价值的重视程度
    - **👑 掌控欲**：你在关系中主动还是被动
    - **🔒 忠诚度**：你对感情专一和边界感的重视程度

    ### 📝 测试须知
    - 共 **35题**，每题4个选项
    - **请凭第一直觉作答**，不要犹豫
    - 没有标准答案，真实最重要
    - 结果包含：人格类型 + 深度分析 + 恋爱建议 + 匹配推荐

    ### ⚡ 温馨提示
    测试结果仅供娱乐与自我探索参考，每个人都是独特的。
    """)

# 初始化 session_state
if 'answers' not in st.session_state:
    st.session_state.answers = [None] * len(QUESTIONS)
if 'submitted' not in st.session_state:
    st.session_state.submitted = False

# 显示进度
answered_count = sum(1 for a in st.session_state.answers if a is not None)
st.markdown(f'<div class="progress-text">📋 已完成 {answered_count}/{len(QUESTIONS)} 题</div>', unsafe_allow_html=True)

# 显示题目
for i, (question, opts) in enumerate(zip(QUESTIONS, OPTIONS)):
    with st.container():
        st.markdown(f'<div class="question-card">', unsafe_allow_html=True)
        st.markdown(f"**Q{i + 1}.** {question}")

        current_answer = st.session_state.answers[i]
        if current_answer in opts:
            idx = opts.index(current_answer)
        else:
            idx = 0

        answer = st.radio(
            "",
            opts,
            key=f"q_{i}",
            label_visibility="collapsed",
            index=idx
        )
        st.session_state.answers[i] = answer
        st.markdown('</div>', unsafe_allow_html=True)

# 提交按钮
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    submitted = st.button("✨ 生成我的恋爱人格 ✨", use_container_width=True)

# 处理提交
if submitted:
    if None in st.session_state.answers:
        st.warning("⚠️ 请完成所有35道题目再提交哦～")
    else:
        st.session_state.submitted = True

if st.session_state.submitted:
    # 计算维度得分
    dimensions = calculate_dimensions(st.session_state.answers)

    # 匹配人格类型
    type_id = match_personality_type(dimensions)
    result = PERSONALITY_TYPES[type_id]

    # 统计选项分布
    a_count = sum(1 for ans in st.session_state.answers if ans and ans.startswith("A"))
    b_count = sum(1 for ans in st.session_state.answers if ans and ans.startswith("B"))
    c_count = sum(1 for ans in st.session_state.answers if ans and ans.startswith("C"))
    d_count = sum(1 for ans in st.session_state.answers if ans and ans.startswith("D"))

    # 生成恋爱建议
    love_tips = get_love_tips(dimensions)

    # 显示结果
    st.balloons()

    # 结果卡片
    st.markdown(f"""
    <div class="result-card">
        <h1>{result['emoji']} {result['name']} {result['emoji']}</h1>
        <p style="font-size: 1.2rem; margin-top: 0.5rem;">💭 {result['desc']}</p>
        <div style="margin-top: 1rem;">
            <span class="badge" style="background: rgba(255,255,255,0.2);">恋爱投入度: {result['love_score']}%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # 深度分析
    st.markdown(f"""
    <div class="analysis-box">
        <h4>🔬 {result['analysis']}</h4>
        <hr>
        <p><strong>⭐ 优势特质：</strong> {result['strength']}</p>
        <p><strong>⚠️ 成长空间：</strong> {result['weakness']}</p>
        <p><strong>💡 专业建议：</strong> {result['advice']}</p>
        <p><strong>🎬 典型代表：</strong> {result['famous']}</p>
    </div>
    """, unsafe_allow_html=True)

    # 恋爱建议
    if love_tips:
        st.markdown("### 📝 给你的专属恋爱小贴士")
        for tip in love_tips:
            st.markdown(f"- {tip}")

    # 匹配推荐
    st.info(f"💞 **最佳恋爱匹配**：{result['match']}")

    # 四维图谱可视化
    st.markdown("### 📊 你的恋爱四维图谱")

    dim_names = {"D1": "💕 依赖度", "D2": "✨ 浪漫值", "D3": "👑 掌控欲", "D4": "🔒 忠诚度"}
    dim_colors = {"D1": "#FF6B6B", "D2": "#FFB347", "D3": "#4ECDC4", "D4": "#95E77E"}
    dim_icons = {"D1": "🫂", "D2": "🎭", "D3": "⚡", "D4": "🔗"}

    for d, name in dim_names.items():
        score = dimensions.get(d, 5)
        st.markdown(f"""
        <div style="margin-bottom: 16px;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                <span><strong>{dim_icons[d]} {name}</strong></span>
                <span><strong>{score}/10</strong></span>
            </div>
            <div class="dimension-bar">
                <div class="dimension-fill" style="width: {score * 10}%; background-color: {dim_colors[d]}"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # 选项分布统计
    col_a, col_b, col_c, col_d = st.columns(4)
    with col_a:
        st.metric("🅰️ 选项", a_count, delta=None)
    with col_b:
        st.metric("🅱️ 选项", b_count, delta=None)
    with col_c:
        st.metric("©️ 选项", c_count, delta=None)
    with col_d:
        st.metric("🅳️ 选项", d_count, delta=None)

    # 分享文案
    st.success(
        f"📢 **分享你的结果**：我刚测出我是【{result['name']}】{result['emoji']}！{result['desc'][:40]}... 快来测测你的恋爱人格！")

    # 重测按钮
    col_reset1, col_reset2, col_reset3 = st.columns([1, 2, 1])
    with col_reset2:
        if st.button("🔄 重新测试", use_container_width=True):
            st.session_state.answers = [None] * len(QUESTIONS)
            st.session_state.submitted = False
            st.rerun()

# 页脚
st.markdown("---")
st.caption("⚡ 本测试基于亲密关系心理学维度模型 | 结果仅供娱乐与自我探索参考 | 每个人都是独特的")