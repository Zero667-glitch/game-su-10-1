import streamlit as st
import random

# --- CẤU HÌNH TRANG ---
st.set_page_config(page_title="Văn Lang - Âu Lạc Game", page_icon="🏹", layout="centered")

# --- STYLE CSS CHO ĐẸP ---
st.markdown("""
    <style>
    .main { background-color: #f5f5dc; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #8b4513; color: white; }
    .stProgress > div > div > div > div { background-color: #d4af37; }
    h1 { color: #8b0000; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

# --- DỮ LIỆU CÂU HỎI ---
if 'questions' not in st.session_state:
    qs_list = [
        {"q": "Kinh đô của nhà nước Văn Lang đặt ở đâu?", "options": ["Cổ Loa (Hà Nội)", "Phong Châu (Phú Thọ)", "Hoa Lư (Ninh Bình)"], "ans": "Phong Châu (Phú Thọ)"},
        {"q": "Tên gọi chung của các vị vua đứng đầu nước Văn Lang là gì?", "options": ["An Dương Vương", "Lạc Long Quân", "Hùng Vương"], "ans": "Hùng Vương"},
        {"q": "Kỹ thuật luyện kim nổi bật nhất thời kỳ này là gì?", "options": ["Đúc đồng Đông Sơn", "Rèn sắt", "Chế tác vàng bạc"], "ans": "Đúc đồng Đông Sơn"},
        {"q": "Vị vua nào đã xây dựng thành Cổ Loa?", "options": ["Hùng Vương thứ 18", "An Dương Vương", "Lý Nam Đế"], "ans": "An Dương Vương"},
        {"q": "Phong tục đặc trưng của người Việt cổ là gì?", "options": ["Mặc Kimono", "Nhuộm răng, ăn trầu", "Uống trà đạo"], "ans": "Nhuộm răng, ăn trầu"}
    ]
    random.shuffle(qs_list)
    st.session_state.questions = qs_list
    st.session_state.score = 0
    st.session_state.current_idx = 0
    st.session_state.game_over = False

# --- GIAO DIỆN APP ---
st.title("🏹 HÀO KHÍ VĂN LANG - ÂU LẠC")
st.write("---")

if not st.session_state.game_over:
    # Hiển thị điểm và tiến độ
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Điểm hiện tại", st.session_state.score)
    with col2:
        st.write(f"Câu hỏi: {st.session_state.current_idx + 1} / 5")
        st.progress((st.session_state.current_idx + 1) / 5)

    # Hiển thị câu hỏi
    q_data = st.session_state.questions[st.session_state.current_idx]
    st.subheader(q_data['q'])

    # Các nút chọn đáp án
    for option in q_data['options']:
        if st.button(option):
            if option == q_data['ans']:
                st.session_state.score += 2
                st.success("✅ Chính xác! (+2 điểm)")
            else:
                st.session_state.score = max(0, st.session_state.score - 1)
                st.error(f"❌ Sai rồi! Đáp án là: {q_data['ans']} (-1 điểm)")
            
            # Chuyển câu hỏi
            if st.session_state.current_idx < 4:
                st.session_state.current_idx += 1
                st.rerun()
            else:
                st.session_state.game_over = True
                st.rerun()

else:
    # Màn hình kết thúc
    st.balloons()
    st.header("🎉 TỔNG KẾT TRÒ CHƠI")
    st.subheader(f"Điểm của bạn: {st.session_state.score} / 10")
    
    if st.session_state.score == 10:
        st.write("🏆 Tuyệt vời! Bạn là một bậc thầy sử học!")
    elif st.session_state.score >= 6:
        st.write("🥈 Khá lắm! Bạn nắm rất vững kiến thức cội nguồn.")
    else:
        st.write("📚 Hãy ôn tập lại Lịch sử 10 để bảo vệ bờ cõi tốt hơn nhé!")

    if st.button("Chơi lại từ đầu"):
        del st.session_state.questions
        st.rerun()

st.write("---")
st.caption("Thiết kế bởi Gemini - Chủ đề Lịch sử 10")
