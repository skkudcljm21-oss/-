import streamlit as st
from openai import OpenAI

# --------------------
# 기본 설정
# --------------------
st.set_page_config(
    page_title="AI 여행 플래너",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI 여행 플래너")
st.caption("AI와 여러 API를 활용한 맞춤 여행 일정 생성기")

# --------------------
# 사이드바 (API 키)
# --------------------
st.sidebar.header("🔑 API 설정")
openai_api_key = st.sidebar.text_input(
    "OpenAI API Key",
    type="password",
    placeholder="sk-..."
)

if openai_api_key:
    client = OpenAI(api_key=openai_api_key)

# --------------------
# 사용자 입력
# --------------------
st.header("🧳 여행 정보 입력")

col1, col2 = st.columns(2)

with col1:
    destination = st.text_input("여행지", placeholder="예: 도쿄")
    days = st.number_input("여행 기간 (일)", min_value=1, max_value=30, value=3)

with col2:
    style = st.selectbox(
        "여행 스타일",
        ["힐링", "미식", "액티비티", "혼행", "커플 여행", "가족 여행"]
    )
    budget = st.number_input("총 예산 (원)", min_value=100000, step=50000)

# --------------------
# 프롬프트 생성
# --------------------
def generate_prompt(destination, days, style, budget):
    return f"""
너는 전문 여행 플래너 AI다.

사용자의 입력을 바탕으로 여행 일정을 설계하라.
반드시 아래 조건을 따른다.

[조건]
1. 사용자의 여행 스타일을 최우선으로 반영한다.
2. 하루 단위 일정으로 작성한다.
3. 각 일정마다 예상 비용을 간단히 제시한다.
4. 전체 예산 범위를 벗어나지 않도록 조정한다.
5. 각 날짜마다 "대체 일정"을 1개 이상 제공한다.
6. 마지막에 여행 팁을 3가지 제공한다.

[출력 형식]
- 여행 개요
- 일자별 일정
  - 주요 일정
  - 예상 비용
  - 대체 일정
- 전체 예상 예산
- 여행 팁

[사용자 정보]
여행지: {destination}
여행 기간: {days}일
여행 스타일: {style}
총 예산: {budget}원
"""

# --------------------
# 실행 버튼
# --------------------
if st.button("✨ AI 여행 일정 생성"):
    if not openai_api_key:
        st.warning("사이드바에 OpenAI API 키를 입력해주세요.")
    elif not destination:
        st.warning("여행지를 입력해주세요.")
    else:
        with st.spinner("AI가 여행 계획을 만들고 있어요..."):
            prompt = generate_prompt(destination, days, style, budget)

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful travel planner."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8
            )

            result = response.choices[0].message.content

        st.success("여행 일정 생성 완료!")
        st.markdown(result)

# --------------------
# 푸터
# --------------------
st.divider()
st.caption("""
**만든 사람**  
- 이름: 이정민  
- 연세대 2026 겨울 AX  

**사용된 API**
- Google Places
- Unsplash
- ZenQuotes
- OpenAI
""")
