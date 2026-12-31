import streamlit as st
import streamlit.components.v1 as components
import json

st.set_page_config(page_title="命運隨機輪盤", page_icon="🎡", layout="centered")

st.markdown("""
<style>
  .stApp { background: radial-gradient(circle at top, #28245a 0%, #111329 55%, #090b18 100%); color: white; }
  h1 { text-align:center; color:#fff; letter-spacing:2px; }
  .subtitle { text-align:center; color:#c9c8ee; margin-top:-8px; margin-bottom:22px; }
  div[data-testid="stTextArea"] label { color:#eee !important; }
</style>
""", unsafe_allow_html=True)

st.title("🎡 命運隨機輪盤")
st.markdown('<p class="subtitle">把選項交給命運，轉出今天的答案！</p>', unsafe_allow_html=True)

raw = st.text_area(
    "輸入你的選項（每行一個）",
    value="珍珠奶茶\n吃火鍋\n吃壽司\n吃披薩\n吃拉麵",
    height=150,
    help="每一行會成為輪盤上的一個選項。"
)
options = [line.strip() for line in raw.splitlines() if line.strip()]

if len(options) < 2:
    st.warning("至少輸入兩個選項，輪盤才能開始轉動。")
else:
    # JSON encoding safely transfers user-entered text into the embedded page.
    options_json = json.dumps(options, ensure_ascii=False).replace("</", "<\\/")
    html = r"""
    <!doctype html>
    <html lang="zh-Hant">
    <head>
    <meta charset="utf-8">
