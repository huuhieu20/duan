import streamlit as st

# Hàm fix link YouTube Shorts -> Watch
def fix_youtube_url(url: str) -> str:
    if "youtube.com/shorts/" in url:
        video_id = url.split("/")[-1].split("?")[0]
        return f"https://www.youtube.com/watch?v={video_id}"
    return url

st.title("📚 Thư viện Thức ăn")

# Chia layout thành 5 cột
col1, col2, col3, col4, col5 = st.columns(5)

# 🍔 Burger
with col1:
    if st.button("🍔 Burger"):
        st.header("Thông tin về Burger")
        st.image(
            "https://www.popsci.com/wp-content/uploads/2019/11/07/QDAYJRT4D5BFNNI72QBPU73BDQ.jpg?w=2048",
            caption="Burger"
        )
        st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
        st.video(fix_youtube_url("https://www.youtube.com/shorts/HAReLKXw6eo"))

# 🍕 Pizza
with col2:
    if st.button("🍕 Pizza"):
        st.header("Thông tin về Pizza")
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/d/d3/Supreme_pizza.jpg",
            caption="Pizza"
        )
        st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3")
        st.video(fix_youtube_url("https://www.youtube.com/shorts/dxdR0Y53DTI"))

# 🍣 Sushi (sửa link ảnh trực tiếp)
with col3:
    if st.button("🍣 Sushi"):
        st.header("Thông tin về Sushi")
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/6/60/Sushi_platter.jpg",
            caption="Sushi"
        )
        st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3")
        st.video(fix_youtube_url("https://www.youtube.com/shorts/iv9fX0xYNPQ"))

# 🍜 Ramen
with col4:
    if st.button("🍜 Ramen"):
        st.header("Thông tin về Ramen")
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/d/dc/Shoyu_Ramen.jpg",
            caption="Ramen"
        )
        st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3")
        st.video(fix_youtube_url("https://www.youtube.com/shorts/8dPfjoLWn_o"))

# 🍩 Donut (sửa link ảnh trực tiếp)
with col5:
    if st.button("🍩 Donut"):
        st.header("Thông tin về Donut")
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/0/05/Glazed-Donut.jpg",
            caption="Donut"
        )
        st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3")
        st.video(fix_youtube_url("https://www.youtube.com/shorts/aQXvu_jLLYY"))
