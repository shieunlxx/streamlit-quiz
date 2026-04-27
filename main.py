import streamlit as st
import time

# 1. 첫 화면 설정
st.set_page_config(page_title="중간고사 대체 과제")
st.title("상식 퀴즈 앱")
st.sidebar.write("학번: 2021204048")  
st.sidebar.write("이름: 이시은")      

# 2. 캐싱 기능 
@st.cache_data
def get_quiz_data():
    time.sleep(2)
    return [
        {"q": "대한민국의 수도는?", "a": ["서울", "부산", "인천"], "correct": "서울"},
        {"q": "Streamlit은 어떤 언어 기반인가요?", "a": ["Java", "Python", "C++"], "correct": "Python"},
        {"q": "올해는 몇 년도인가요?", "a": ["2024", "2025", "2026"], "correct": "2026"}
    ]

# 3. 로그인 상태 관리 
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.header("로그인")
    user_id = st.text_input("아이디 (test 입력)")
    user_pw = st.text_input("비밀번호 (1234 입력)", type="password")
    
    if st.button("로그인"):
        if user_id == "test" and user_pw == "1234":
            st.session_state.logged_in = True
            st.success("로그인 성공!")
            st.rerun()
        else:
            st.error("아이디 또는 비밀번호가 틀렸습니다.")
else:
    # 4. 퀴즈 기능 구현
    st.header("퀴즈를 풀어보세요!")
    quiz_data = get_quiz_data() 
    
    score = 0
    with st.form("quiz_form"):
        user_answers = []
        for i, item in enumerate(quiz_data):
            ans = st.radio(f"Q{i+1}. {item['q']}", item['a'], key=i)
            user_answers.append(ans)
        
        submitted = st.form_submit_button("결과 확인")
        
        if submitted:
            for i, item in enumerate(quiz_data):
                if user_answers[i] == item['correct']:
                    score += 1
            
            st.balloons()
            st.write(f"### 최종 점수: {score} / {len(quiz_data)}")
            if score == len(quiz_data):
                st.success("만점입니다! 축하드려요!")
    
    if st.button("로그아웃"):
        st.session_state.logged_in = False
        st.rerun()