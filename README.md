# 세법 에이전트 - 배포 방법 (5분 소요)

## 1단계. GitHub에 올리기
완료됨 - 이 저장소가 그 결과입니다.

## 2단계. Streamlit Cloud에 배포하기 (무료)
1. https://share.streamlit.io 접속 → GitHub 계정으로 로그인
2. "New app" 클릭 → 이 저장소(tax-agent) 선택 → main file은 app.py 선택
3. "Deploy" 클릭 → 1~2분 기다리면 https://xxxxx.streamlit.app 주소가 생성됨

## 3단계. API 키 발급받기
1. https://console.anthropic.com 접속 → 로그인/가입
2. 왼쪽 메뉴에서 "API Keys" → "Create Key"
3. 발급된 키(sk-ant-... 로 시작)를 복사해두기
4. 결제수단 등록 필요 (사용한 만큼만 소액 청구, 개인 테스트는 한 달 1~2만원 이내)

## 4단계. 사용하기
1. 배포된 홈페이지 주소로 접속
2. 왼쪽 사이드바에 API 키 붙여넣기
3. 채팅창에 세무 질문 입력 → 답변 확인

## 참고
- API 키는 서버에 저장되지 않고, 접속할 때마다 브라우저에 입력해야 합니다 (보안).
- 지금 버전은 법인세법·부가세법 PDF를 자동으로 읽지는 않고,
  Claude의 일반 지식 + 프로젝트 지침(세무검토 프로세스, 답변형식)만 반영되어 있습니다.
