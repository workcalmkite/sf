import streamlit as st
import random
import time

# 게임 리스트 (12가지)
games = [
    "숫자 맞추기 게임", 
    "가위바위보", 
    "틱택토", 
    "단어 맞추기", 
    "퀴즈 게임", 
    "간단한 메모리 게임", 
    "주사위 굴리기", 
    "카드 맞추기", 
    "점수 누적 게임", 
    "산수 게임", 
    "추억의 피하기 게임", 
    "행운의 뽑기 게임"
]

# 세션 상태 초기화
if "last_game_time" not in st.session_state:
    st.session_state.last_game_time = 0
if "current_game" not in st.session_state:
    st.session_state.current_game = random.choice(games)
if "current_problem" not in st.session_state:
    st.session_state.current_problem = None

# 3분 = 180초
current_time = time.time()
if current_time - st.session_state.last_game_time > 180:
    st.session_state.current_game = random.choice(games)
    st.session_state.last_game_time = current_time
    st.session_state.current_problem = None  # 새 게임 시작 시 문제 초기화

st.title("⏳ 3분마다 바뀌는 랜덤 게임")
st.subheader(f"🎮 현재 게임: {st.session_state.current_game}")

# 문제 생성 함수
def generate_number_problem():
    return random.randint(1, 10)

def generate_rps_problem():
    return random.choice(["가위", "바위", "보"])

# 숫자 맞추기 게임
if st.session_state.current_game == "숫자 맞추기 게임":
    if st.session_state.current_problem is None:
        st.session_state.current_problem = generate_number_problem()

    guess = st.number_input("1~10 사이 숫자를 맞춰보세요!", min_value=1, max_value=10, step=1)
    if st.button("확인"):
        if guess == st.session_state.current_problem:
            st.success("정답! 🎉 새로운 문제가 나왔습니다.")
            st.session_state.current_problem = generate_number_problem()
        else:
            st.error(f"틀렸습니다! 다시 도전해보세요.")

# 가위바위보 게임
elif st.session_state.current_game == "가위바위보":
    user_choice = st.selectbox("가위, 바위, 보를 선택하세요:", ["가위", "바위", "보"])
    if st.button("결과 보기"):
        ai_choice = generate_rps_problem()
        st.write(f"AI 선택: {ai_choice}")
        if user_choice == ai_choice:
            st.info("무승부! 새로운 라운드 시작!")
        elif (user_choice == "가위" and ai_choice == "보") or \
             (user_choice == "바위" and ai_choice == "가위") or \
             (user_choice == "보" and ai_choice == "바위"):
            st.success("이겼습니다! 🎉 새로운 라운드 시작!")
        else:
            st.error("졌습니다! 😢 다시 시도해보세요.")

# 나머지 게임은 placeholder
else:
    st.info("게임 내용은 예시로 간단히 구현됩니다. 문제는 클릭할 때마다 새로 생성 가능.")
