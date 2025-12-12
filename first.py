import streamlit as st

st.set_page_config(page_title="相册", page_icon="😀")
st.title("动物相册")

if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

images = [
    {
        'url': "https://img95.699pic.com/photo/50484/2349.jpg_wh300.jpg!/fh/300/quality/90",
        'text': "老虎"
    },
    {
        'url': "https://img.shetu66.com/2023/06/28/1687920981963810.png",
        'text': "猪"
    },
    {
        'url': "https://live.staticflickr.com/2686/4497672316_d283310530_3k.jpg",
        'text': "狮子"
    }
]

st.image(images[st.session_state['ind']]['url'], caption=images[st.session_state['ind']]['text'])

def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)
def prevImg():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)

c1, c2 = st.columns(2)
c1, c2 = st.columns((2, 2))

with c1:
    st.button("上一张", on_click=prevImg, use_container_width=True)
with c2:
    st.button("下一张", on_click=nextImg, use_container_width=True)
