import streamlit as st
import random

from streamlit import session_state

st.title("🎲 Dice Battle out of 5")
st.caption("Roll the dice - higher number wins!!")

DICE = {
    1: "1️⃣",
    2: "2️⃣",
    3: "3️⃣",
    4: "4️⃣",
    5: "5️⃣",
    6: "6️⃣",
}

if "round" not in st.session_state:
    st.session_state.round = 1
    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.finished = False
    st.session_state.last_player = None
    st.session_state.last_computer = None
    st.session_state.last_result = ""


col1, col2, col3 =st.columns(3)
col1.metric("Round", f"{session_state.round}/5" if not st.session_state.finished else "Done")
col2.metric("Player Score", st.session_state.player_score)
col3.metric("Computer Score", st.session_state.computer_score)
st.write("---")

if not st.session_state.finished:
    if st.button("🎲 Roll Dice"):
        player_roll = random.randint(1,6)
        computer_roll = random.randint(1,6)

        st.session_state.last_player = player_roll
        st.session_state.last_computer = computer_roll

        if player_roll > computer_roll:
            st.session_state.player_score += 1
            st.session_state.last_result = "You win!"
        elif computer_roll > player_roll:
            st.session_state.computer_score += 1
            st.session_state.last_result = "You Lose"
        else:
            st.session_state.last_result = "Tie!"

        st.session_state.round += 1
        if st.session_state.round > 5:
            st.session_state.finished = True

if st.session_state.last_player is not None:
    left,mid,right = st.columns([1,0.2,1])

    with left:
        st.subheader("👶Player")
        st.markdown(
            f"<div style='font-size: 110 px; text-align:center; '>{DICE[st.session_state.last_player]}</div>",
            unsafe_allow_html = True,)
        st.write(f"Rolled: **{st.session_state.last_player}**")

    with right:
        st.subheader("💻Computer")
        st.markdown(
            f"<div style-'font-size: 110 px; text-align: center;'>{DICE[st.session_state.last_computer]}</div>",
            unsafe_allow_html=True,)
        st.write(f"Rolled: **{st.session_state.last_computer}**")

    st.write("")
    st.info(st.session_state.last_result)


if st.session_state.finished:
    st.write("---")
    st.subheader("🏁 Game Over")

    if st.session_state.player_score > st.session_state.computer_score:
        st.success("🎉 You won the game!!!")
    elif st.session_state.computer_score > st.session_state.player_score:
        st.error("😭Computer won")
    else:
        st.info("Tie🤝")

    st.write(
        f"Final Score - Player: **{st.session_state.player_score}** | Computer  ** {st.session_state.computer_score}**"
)

    if st.button("Restart"):
        st.session_state.round = 1
        st.session_state.player_score = 0
        st.session_state.computer_score = 0
        st.session_state = False
        st.session_state.last_player = None
        st.session_state.last_computer = None
        st.session_state.last_result = ""

