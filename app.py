import streamlit as st
import json
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Gemini 우주 탐험대",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    .space-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.5);
    }
    .space-title {
        color: #6366f1;
        font-weight: bold;
        font-size: 1.4rem;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# 2. Sidebar Configuration
st.sidebar.markdown("# 🚀 Gemini 우주 탐험대")
st.sidebar.markdown("신비로운 우주와 천문학의 세계에 오신 것을 환영합니다! 💫")

# API Key Section
st.sidebar.subheader("🔑 API Key 입력")
api_key = st.sidebar.text_input(
    "Google Gemini API Key",
    type="password",
    placeholder="AI Studio API Key를 입력하세요...",
    help="Gemini API Key는 외부에 저장되지 않고 세션 내에서만 안전하게 동작합니다."
)

st.sidebar.markdown(
    "🔗 **[Google AI Studio에서 API 키 받기](https://aistudio.google.com/)**"
)

if api_key:
    st.sidebar.success("✅ API Key 설정 완료!")
    st.session_state["api_key"] = api_key
else:
    st.sidebar.warning("⚠️ API Key를 입력해야 작동합니다.")
    st.session_state["api_key"] = None

st.sidebar.divider()

# Mode Selection
st.sidebar.subheader("📌 학습 모드 선택")
learning_mode = st.sidebar.radio(
    "어디로 탐험을 떠나볼까요?",
    [
        "💬 우주 탐험 Q&A (대화형 튜터)",
        "🧩 천문학 퀴즈 대결",
        "🪐 AI 가상 우주 도감"
    ]
)

st.sidebar.divider()
st.sidebar.info("💡 **모델**: `gemini-3.5-flash-lite` 사용중")

# Help helper function to initialize client
def get_gemini_client():
    key = st.session_state.get("api_key")
    if not key:
        return None
    try:
        return genai.Client(api_key=key)
    except Exception as e:
        st.error(f"클라이언트 초기화 실패: {e}")
        return None

# ==============================================================================
# MAIN PAGE ROUTING & RENDERING
# ==============================================================================

# API Key Validation check at start
if not st.session_state.get("api_key"):
    st.title("🌌 신비로운 우주 탐험대에 합류하세요!")
    st.write("---")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        💫 **Gemini 우주 탐험대**는 최신 AI 기술인 `gemini-3.5-flash-lite`와 결합하여 우주와 천문학을 재미있게 탐구할 수 있는 대화형 학습 도구입니다.
        
        ### 🌟 탐험을 시작하는 방법:
        1. 왼쪽 사이드바에서 **Google AI Studio** 링크로 이동하여 무료 API Key를 발급받으세요.
        2. 발급받은 API Key를 사이드바의 **API Key 입력 상자**에 붙여넣어 주세요.
        3. 아래의 다채로운 학습 모드 중 원하는 탐험 코스를 골라 출발하세요!
        
        ---
        ### 🛰️ 준비된 세 가지 탐험 모드:
        - **💬 우주 탐험 Q&A (대화형 튜터)**: 다정하고 재미있는 우주 탐험가 '아스트로' 튜터와 나누는 생생한 대화!
        - **🧩 천문학 퀴즈 대결**: 우주 난이도별 맞춤형 퀴즈를 풀고 상세한 우주 상식 해설 학습!
        - **🪐 AI 가상 우주 도감**: 행성, 블랙홀 등 궁금한 천체의 디테일한 프로필과 관측 팁 카드 열람!
        """)
    with col2:
        st.image("https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=600&q=80", caption="우주의 신비를 함께 찾아 나섭니다.")
    st.stop()

# Client setup
client = get_gemini_client()
if not client:
    st.error("API Key를 다시 확인해 주세요.")
    st.stop()

# ------------------------------------------------------------------------------
# [모드 1] 💬 우주 탐험 Q&A (대화형 튜터)
# ------------------------------------------------------------------------------
if learning_mode == "💬 우주 탐험 Q&A (대화형 튜터)":
    st.title("💬 우주 탐험 Q&A: 아스트로 튜터")
    st.write("다정하고 박식한 우주 탐험가 튜터 **'아스트로'**와 자유롭게 대화해 보세요! 🧑‍🚀")
    
    # Initialize message list in session
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "안녕! 나는 우주 탐험가 AI 튜터 아스트로야. 💫 블랙홀, 별의 탄생, 머나먼 은하수까지! 우주에 대해 궁금한 건 뭐든지 물어봐. 재미있고 쉽게 설명해 줄게! 🚀"}
        ]

    # Quick Question Buttons
    st.write("💡 **자주 묻는 질문들 (클릭하여 질문해보세요!)**")
    q_cols = st.columns(3)
    quick_questions = [
        "블랙홀 속으로 들어가면 어떻게 되나요? 🕳️",
        "제임스 웹 망원경이 뭔가요? 🛰️",
        "외계 생명체는 진짜 존재할까요? 👽"
    ]
    
    clicked_question = None
    for idx, q_text in enumerate(quick_questions):
        with q_cols[idx]:
            if st.button(q_text, key=f"qq_{idx}", use_container_width=True):
                clicked_question = q_text

    # Display chat messages from history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Setup the prompt to be sent to Gemini
    user_input = st.chat_input("아스트로에게 우주에 대해 물어보세요...")
    
    # Trigger dialog if quick question button was clicked or user typed input
    query_to_send = clicked_question or user_input
    
    if query_to_send:
        # If user inputted, render immediately
        if not clicked_question:
            with st.chat_message("user"):
                st.markdown(query_to_send)
        st.session_state.messages.append({"role": "user", "content": query_to_send})
        
        # Build prompt & system instruction
        system_instruction = (
            "너는 다정하고 박식한 우주 탐험가 AI 튜터 '아스트로'야. "
            "초·중·고 학생들이 이해하기 쉬운 비유와 예시를 들어 질문에 흥미롭고 재미있게 답해줘. "
            "답변의 끝부분에는 반드시 우주에 대한 가벼운 퀴즈나 추가 질문을 던져서 학생들의 호기심을 계속 자극해줘."
        )
        
        # Display assistant response placeholder
        with st.chat_message("assistant"):
            with st.spinner("아스트로가 망원경으로 우주를 살피는 중... 🔭"):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=st.session_state.messages,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.7,
                        )
                    )
                    assistant_response = response.text
                    st.markdown(assistant_response)
                    st.session_state.messages.append({"role": "assistant", "content": assistant_response})
                    # Force rerun to clean button state if quick question was used
                    if clicked_question:
                        st.rerun()
                except Exception as e:
                    st.error(f"오류가 발생했습니다: {e}")

# ------------------------------------------------------------------------------
# [모드 2] 🧩 천문학 퀴즈 대결
# ------------------------------------------------------------------------------
elif learning_mode == "🧩 천문학 퀴즈 대결":
    st.title("🧩 천문학 퀴즈 대결")
    st.write("나에게 맞는 우주 난이도와 주제를 선택하여 퀴즈를 풀어보세요! 🚀")

    col1, col2 = st.columns(2)
    with col1:
        difficulty = st.selectbox("난이도 선택", ["쉬움 (초등학생 수준)", "보통 (중·고등학생 수준)", "어려움 (천문 매니아 수준)"])
    with col2:
        topic = st.selectbox("주제 선택", ["태양계 탐사", "별과 은하수", "우주 탐사 역사와 신비"])

    # Quiz Session State Management
    if "quiz_data" not in st.session_state:
        st.session_state.quiz_data = None
    if "selected_answer" not in st.session_state:
        st.session_state.selected_answer = None
    if "submitted" not in st.session_state:
        st.session_state.submitted = False

    # Trigger New Quiz Generation
    if st.button("✨ 우주 퀴즈 생성하기", type="primary", use_container_width=True):
        st.session_state.quiz_data = None
        st.session_state.selected_answer = None
        st.session_state.submitted = False
        
        with st.spinner("우주 지식을 모아 퀴즈를 제작하고 있어요... 🪐"):
            # Set up Schema for Structured JSON response to make sure Streamlit can display it
            quiz_schema = {
                "type": "OBJECT",
                "properties": {
                    "question": {"type": "STRING", "description": "The quiz question text."},
                    "options": {
                        "type": "ARRAY", 
                        "items": {"type": "STRING"},
                        "description": "Exactly 4 options for the quiz."
                    },
                    "answer_index": {"type": "INTEGER", "description": "0-based index of the correct option (0, 1, 2, or 3)."},
                    "explanation": {"type": "STRING", "description": "Detailed space trivia explanation for the correct answer."}
                },
                "required": ["question", "options", "answer_index", "explanation"]
            }

            prompt = (
                f"난이도: {difficulty}\n"
                f"주제: {topic}\n"
                f"사용자가 재미있게 풀 수 있는 천문학 객관식 퀴즈 1문제를 한국어로 생성해줘."
            )

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=quiz_schema,
                        temperature=0.8,
                    )
                )
                st.session_state.quiz_data = json.loads(response.text)
            except Exception as e:
                st.error(f"퀴즈를 가져오는 도중 오류가 발생했습니다: {e}")

    # Render Current Quiz if present
    if st.session_state.quiz_data:
        quiz = st.session_state.quiz_data
        
        st.write("---")
        st.subheader("📢 퀴즈 질문")
        st.info(quiz["question"])

        # Radio button choice
        selected = st.radio(
            "올바른 정답을 골라주세요:",
            quiz["options"],
            index=None,
            key="quiz_option_selector"
        )
        
        # Submit Answer Button
        if selected and not st.session_state.submitted:
            if st.button("🛰️ 답안 제출하기"):
                st.session_state.selected_answer = selected
                st.session_state.submitted = True
                st.rerun()

        # Display results and explanation
        if st.session_state.submitted:
            correct_ans = quiz["options"][quiz["answer_index"]]
            user_ans = st.session_state.selected_answer
            
            st.write("---")
            if user_ans == correct_ans:
                st.success("🎉 정답입니다! 우주의 기운이 당신을 향하고 있어요! 🌠")
            else:
                st.error(f"😢 아쉽게도 오답입니다! 정답은 [{correct_ans}] 이었습니다.")
            
            st.markdown(f"""
            <div class="space-card">
                <div class="space-title">🌌 탐험가의 돋보기 해설</div>
                <p style="font-size: 1rem; line-height: 1.6;">{quiz["explanation"]}</p>
            </div>
            """, unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# [모드 3] 🪐 AI 가상 우주 도감
# ------------------------------------------------------------------------------
elif learning_mode == "🪐 AI 가상 우주 도감":
    st.title("🪐 AI 가상 우주 도감")
    st.write("신비로운 천체 정보를 입력하거나 선택하여 상세한 탐사 도감을 열어보세요! 🔭")

    preset_planets = ["토성 (Saturn)", "목성 (Jupiter)", "안드로메다 은하 (Andromeda)", "게성운 (Crab Nebula)", "초거대 블랙홀 (Supermassive Black Hole)", "태양 (Sun)"]
    selected_preset = st.selectbox("추천 천체 둘러보기", ["직접 검색"] + preset_planets)

    if selected_preset == "직접 검색":
        target_object = st.text_input("알고 싶은 천체 이름을 한글이나 영어로 입력하세요 (예: 화성, 중성자별, 플레이아데스 성단):", "")
    else:
        target_object = selected_preset

    if target_object:
        if st.button(f"🔍 {target_object} 도감 탐색하기", type="primary"):
            with st.spinner(f"빛의 속도로 {target_object}의 정보를 수집하고 있습니다... 🛸"):
                
                # Structured JSON response schema to get a beautifully divided card profile
                docam_schema = {
                    "type": "OBJECT",
                    "properties": {
                        "name": {"type": "STRING", "description": "Name of the space object"},
                        "profile": {"type": "STRING", "description": "Key statistics/parameters as a bullet list (e.g. Size, Type, distance from Earth)"},
                        "history_features": {"type": "STRING", "description": "Discovery history and prominent physical characteristics"},
                        "trivia": {"type": "STRING", "description": "Mystical and amazing trivia or mindblowing facts about it"},
                        "observation_tip": {"type": "STRING", "description": "Tips on how to view it (telescope type, season, locations)"}
                    },
                    "required": ["name", "profile", "history_features", "trivia", "observation_tip"]
                }
                
                prompt = f"우주 천체 '{target_object}'에 대한 상세 도감 프로필을 작성해줘."
                
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            response_mime_type="application/json",
                            response_schema=docam_schema,
                            temperature=0.5,
                        )
                    )
                    data = json.loads(response.text)
                    
                    st.write("---")
                    st.header(f"✨ 도감 데이터: {data['name']}")
                    
                    # Columns layout for presentation
                    col_info, col_img = st.columns([2, 1])
                    with col_info:
                        st.markdown(f"""
                        <div class="space-card">
                            <div class="space-title">📊 기본 프로필 (Profile)</div>
                            <p style="white-space: pre-wrap;">{data['profile']}</p>
                        </div>
                        <div class="space-card">
                            <div class="space-title">⭐ 발견 및 주요 특징 (Discovery & Features)</div>
                            <p>{data['history_features']}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col_img:
                        st.markdown(f"""
                        <div class="space-card">
                            <div class="space-title">💡 신비로운 우주 상식</div>
                            <p>{data['trivia']}</p>
                        </div>
                        <div class="space-card">
                            <div class="space-title">🔭 탐사 관측 팁</div>
                            <p>{data['observation_tip']}</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"도감 정보를 생성하지 못했습니다: {e}")
