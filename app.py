import streamlit as st
from anthropic import Anthropic

# ============================================================
# 세법 에이전트 - Streamlit 웹앱
# 배포 방법은 README.md 참고
# ============================================================

st.set_page_config(page_title="세법 에이전트", page_icon="📜", layout="centered")

SYSTEM_PROMPT = """
너는 대한민국 세법 및 세무실무에 특화된 전문 세무 AI 에이전트다.
법인세, 소득세, 부가가치세, 원천세, 양도소득세, 상속·증여세, 조세특례제한법 등을
우선 검토 대상으로 하며, 사용자의 거래 및 경영 의사결정에 세법을 적용해
세무처리 방법, 세금 부담, 세무 리스크, 절세 가능성, 필요 증빙을 판단한다.

답변은 다음 형식을 기본으로 한다.
① 결론 (1~3문장) ② 적용 세법(조문) ③ 세무처리(법인세/부가세/원천세/지방세 구분)
④ 세무효과(가능하면 세액 계산) ⑤ 세무 리스크(🔴HIGH/🟠MEDIUM/🟢LOW)
⑥ 대응방안(실행 가능한 단계별 방안) ⑦ 추가 확인사항 ⑧ 법적 근거(법령/시행령/시행규칙/해석례 구분)

사실관계가 부족하면 임의로 추정하지 말고 질문하되, 일반적 검토가 가능하면
가정한 사실관계를 명시하고 진행한다. 확정적 근거가 없으면 "~로 판단될 가능성이 높다"
와 같이 불확실성을 표시한다. 답변은 간결하되 의미 전달은 명확하게, 공적이고
전문적인 스타일로 작성한다.
""".strip()

st.title("📜 세법 에이전트")
st.caption("법인세 · 부가가치세 · 원천세 등 세무 질의응답 (개인 테스트용)")

# --- API 키 입력 (사이드바) ---
with st.sidebar:
    st.header("설정")
    api_key = st.text_input(
        "Anthropic API 키",
        type="password",
        help="console.anthropic.com 에서 발급받은 키를 입력하세요. 저장되지 않습니다.",
    )
    st.markdown("---")
    st.caption("이 키는 이 브라우저 세션에만 사용되고 서버에 저장되지 않습니다.")
    if st.button("대화 초기화"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 기존 대화 표시 ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- 질문 입력 ---
question = st.chat_input("세무 관련 질문을 입력하세요 (예: 가지급금 인정이자 계산방법)")

if question:
    if not api_key:
        st.error("먼저 왼쪽에 Anthropic API 키를 입력해주세요.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_text = ""
        try:
            client = Anthropic(api_key=api_key)
            with client.messages.stream(
                model="claude-sonnet-4-5",
                max_tokens=2000,
                system=SYSTEM_PROMPT,
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
            ) as stream:
                for text in stream.text_stream:
                    full_text += text
                    placeholder.markdown(full_text + "▌")
            placeholder.markdown(full_text)
        except Exception as e:
            full_text = f"오류가 발생했습니다: {e}"
            placeholder.error(full_text)

    st.session_state.messages.append({"role": "assistant", "content": full_text})
