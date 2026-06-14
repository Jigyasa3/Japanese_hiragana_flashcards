import streamlit as st
import random

# 1. Define the vocabulary pool (Vowels, K-row, S-row)
VOCAB_POOL = [
    {"hiragana": "すし", "romaji": "sushi", "english": "sushi"},
    {"hiragana": "あか", "romaji": "aka", "english": "red"},
    {"hiragana": "あお", "romaji": "ao", "english": "blue"},
    {"hiragana": "いいえ", "romaji": "iie", "english": "no"},
    {"hiragana": "きく", "romaji": "kiku", "english": "to listen"},
    {"hiragana": "いす", "romaji": "isu", "english": "chair"},
    {"hiragana": "おかし", "romaji": "okashi", "english": "sweets"},
    {"hiragana": "そこ", "romaji": "soko", "english": "there"},
    {"hiragana": "せかい", "romaji": "sekai", "english": "world"},
    {"hiragana": "うそ", "romaji": "uso", "english": "lie"},
    {"hiragana": "かさ", "romaji": "kasa", "english": "umbrella"},
    {"hiragana": "うし", "romaji": "ushi", "english": "cow"},
    {"hiragana": "あき", "romaji": "aki", "english": "autumn"},
    {"hiragana": "こえ", "romaji": "koe", "english": "voice"},
    {"hiragana": "けさ", "romaji": "kesa", "english": "this morning"},
    {"hiragana": "うえ", "romaji": "ue", "english": "up"},
    {"hiragana": "えき", "romaji": "eki", "english": "station"},
    {"hiragana": "かく", "romaji": "kaku", "english": "to write"},
    {"hiragana": "あさ", "romaji": "asa", "english": "morning"},
    {"hiragana": "さけ", "romaji": "sake", "english": "sake"}
]

st.set_page_config(page_title="Hiragana Quiz App", page_icon="🇯🇵")
st.title("🇯🇵 Hiragana Practice App")
st.write("Rows: Vowels (あ), K-Row (か), S-Row (さ)")

# 2. Initialize Session State so questions persist during typing/submitting
if "initialized" not in st.session_state or st.button("🔄 Generate New Quiz"):
    st.session_state.initialized = True
    
    # Shuffle entire pool to pick unique items
    shuffled_pool = random.sample(VOCAB_POOL, len(VOCAB_POOL))
    
    # Part 1: Pick 5 distinct items for Hiragana -> Romaji (Text input)
    st.session_state.part1_questions = shuffled_pool[0:5]
    
    # Part 2: Pick 5 distinct items for English -> Hiragana (Multiple Choice)
    st.session_state.part2_questions = shuffled_pool[5:10]
    
    # Pre-generate incorrect options for Part 2 multiple choice
    st.session_state.part2_options = []
    for item in st.session_state.part2_questions:
        correct = item["hiragana"]
        # Find wrong options from the rest of the vocabulary pool
        wrong_pool = [v["hiragana"] for v in VOCAB_POOL if v["hiragana"] != correct]
        wrong_choices = random.sample(wrong_pool, 2)
        
        choices = [correct] + wrong_choices
        random.shuffle(choices)
        st.session_state.part2_options.append(choices)

# Form to hold the quiz inputs and prevent premature re-runs
with st.form("quiz_form"):
    
    # --- PART 1: HIRAGANA TO ROMAJI ---
    st.header("Part 1: Hiragana to Romaji")
    st.caption("Type the exact Romaji pronunciation below.")
    
    p1_user_answers = []
    for i, q in enumerate(st.session_state.part1_questions):
        user_ans = st.text_input(f"Question {i+1}: Type the Romaji for **{q['hiragana']}**:", key=f"p1_{i}")
        p1_user_answers.append(user_ans.strip().lower())
        
    st.markdown("---")
    
    # --- PART 2: ENGLISH TO HIRAGANA ---
    st.header("Part 2: English to Hiragana")
    st.caption("Select the correct Hiragana characters.")
    
    p2_user_answers = []
    for i, q in enumerate(st.session_state.part2_questions):
        options = st.session_state.part2_options[i]
        user_ans = st.radio(
            f"Question {i+6}: Select the Hiragana for **'{q['english']}'** (Romaji: *{q['romaji']}*)", 
            options, 
            key=f"p2_{i}"
        )
        p2_user_answers.append(user_ans)

    # Form Submission
    submit = st.form_submit_button("Submit Score")

# 3. Grade Results
if submit:
    st.header("📊 Your Results")
    score = 0
    
    st.subheader("Part 1 Review")
    for i, q in enumerate(st.session_state.part1_questions):
        user = p1_user_answers[i]
        correct = q['romaji']
        if user == correct:
            st.success(f"🔹 Q{i+1}: **{q['hiragana']}** ➔ Your answer '{user}' is Correct!")
            score += 1
        else:
            st.error(f"🔸 Q{i+1}: **{q['hiragana']}** ➔ Expected '{correct}', but you typed '{user if user else '[Blank]'}' (Meaning: *{q['english']}*)")

    st.subheader("Part 2 Review")
    for i, q in enumerate(st.session_state.part2_questions):
        user = p2_user_answers[i]
        correct = q['hiragana']
        if user == correct:
            st.success(f"🔹 Q{i+6}: **'{q['english']}'** ➔ Your choice '{user}' is Correct!")
            score += 1
        else:
            st.error(f"🔸 Q{i+6}: **'{q['english']}'** ➔ Expected '{correct}', but you chose '{user}'")

    # Display final metric breakdown
    st.metric(label="Final Score", value=f"{score} / 10", delta=f"{score*10}% Accuracy")
    if score == 10:
        st.balloons()
