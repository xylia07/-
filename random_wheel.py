import streamlit as st
import streamlit.components.v1 as components
import json

st.set_page_config(page_title="超炫炮隨機輪盤", page_icon="🎡", layout="centered")

st.markdown("""
<style>
  .stApp { background: radial-gradient(circle at top, #28245a 0%, #111329 55%, #090b18 100%); color: white; }
  h1 { text-align:center; color:#fff; letter-spacing:2px; }
  .subtitle { text-align:center; color:#c9c8ee; margin-top:-8px; margin-bottom:22px; }
  div[data-testid="stTextArea"] textarea {
    background: #ffffff !important;
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
    border: 1px solid rgba(193,181,255,.65) !important;
    border-radius: 16px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🎡 超炫炮隨機輪盤")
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
    <style>
      * { box-sizing:border-box; }
      body { margin:0; color:#fff; font-family:Arial,"Noto Sans TC",sans-serif; text-align:center; background:transparent; }
      .stage { position:relative; width:min( min(82vw, 460px), 100%); margin:8px auto 16px; }
      canvas { width:100%; height:auto; display:block; filter:drop-shadow(0 12px 24px #0008); }
      .pin { position:absolute; z-index:2; top:-7px; left:50%; transform:translateX(-50%); width:0;height:0;
        border-left:16px solid transparent;border-right:16px solid transparent;border-top:34px solid #fff;
        filter:drop-shadow(0 3px 3px #0008); }
      .hub { position:absolute; width:54px;height:54px; border-radius:50%; background:linear-gradient(145deg,#fff,#b8b8d9);
        border:5px solid #514c91; left:50%;top:50%;transform:translate(-50%,-50%); box-shadow:0 2px 12px #0008; pointer-events:none; }
      button { border:0; border-radius:999px; padding:14px 38px; font-size:19px; font-weight:800; color:#21183d;
        background:linear-gradient(100deg,#ffe66d,#ff9f68); box-shadow:0 5px 0 #a84f59,0 10px 22px #0005;
        cursor:pointer; transition:transform .15s,filter .15s; }
      button:hover { transform:translateY(-2px);filter:brightness(1.08); }
      button:active { transform:translateY(3px);box-shadow:0 2px 0 #a84f59; }
      button:disabled { opacity:.55;cursor:wait; }
      #result { min-height:42px; margin:20px 0 4px; font-size:23px; font-weight:800; color:#ffe66d; }
      .hint { color:#bdbbdc;font-size:13px; }
      @keyframes pop { 0%{transform:scale(.5);opacity:0} 75%{transform:scale(1.12)} 100%{transform:scale(1);opacity:1} }
      .pop { animation:pop .5s ease-out; }
    </style>
    </head>
    <body>
      <div class="stage">
        <div class="pin"></div>
        <canvas id="wheel" width="700" height="700"></canvas>
        <div class="hub"></div>
      </div>
      <button id="spin">✨ 開始命運轉盤！</button>
      <div id="result" aria-live="polite"></div>
      <div class="hint">輪盤會加速旋轉，然後慢慢停在命運選中的答案上。</div>
    <script>
      const options = __OPTIONS__;
      const canvas = document.getElementById('wheel');
      const ctx = canvas.getContext('2d');
      const spinButton = document.getElementById('spin');
      const result = document.getElementById('result');
      const colors = ['#7167e8','#e85d9e','#f29e4c','#42b7a5','#4f83cc','#a16ae8','#e66b5c','#68a85d'];
      const n = options.length, arc = Math.PI * 2 / n;
      let angle = 0, spinning = false;

      function draw() {
        const cx=350, cy=350, radius=330;
        ctx.clearRect(0,0,700,700);
        for(let i=0;i<n;i++) {
          const start=angle+i*arc-Math.PI/2;
          ctx.beginPath(); ctx.moveTo(cx,cy); ctx.arc(cx,cy,radius,start,start+arc); ctx.closePath();
          ctx.fillStyle=colors[i%colors.length]; ctx.fill();
          ctx.strokeStyle='#ffffffaa'; ctx.lineWidth=4; ctx.stroke();
          ctx.save(); ctx.translate(cx,cy); ctx.rotate(start+arc/2);
          ctx.textAlign='right'; ctx.textBaseline='middle'; ctx.fillStyle='#fff';
          let label=options[i];
          ctx.font='bold 25px Arial,"Noto Sans TC",sans-serif';
          while(ctx.measureText(label).width>220 && label.length>4) label=label.slice(0,-2)+'…';
          ctx.shadowColor='#0005';ctx.shadowBlur=3;
          ctx.fillText(label, radius-28, 0); ctx.restore();
        }
        ctx.beginPath();ctx.arc(cx,cy,radius,0,Math.PI*2);ctx.strokeStyle='#fff';ctx.lineWidth=10;ctx.stroke();
      }
      draw();

      spinButton.addEventListener('click', () => {
        if(spinning) return;
        spinning=true;spinButton.disabled=true;result.textContent='命運正在轉動中……';result.classList.remove('pop');
        const winner=Math.floor(Math.random()*n);
        // Pointer is at the top. Aim the center of the selected slice there.
        const current=((angle%(Math.PI*2))+(Math.PI*2))%(Math.PI*2);
        const targetMod=((-(winner+0.5)*arc)%(Math.PI*2)+(Math.PI*2))%(Math.PI*2);
        let delta=(targetMod-current+Math.PI*2)%(Math.PI*2);
        delta += (6+Math.floor(Math.random()*4))*Math.PI*2;
        const startAngle=angle, endAngle=angle+delta, duration=5200, startTime=performance.now();
        function animate(now) {
          const t=Math.min(1,(now-startTime)/duration);
          const eased=1-Math.pow(1-t,4);
          angle=startAngle+(endAngle-startAngle)*eased;draw();
          if(t<1) requestAnimationFrame(animate);
          else {
            angle=endAngle;draw();spinning=false;spinButton.disabled=false;
            result.textContent='🎉 抽中了：'+options[winner]+'！';
            result.classList.add('pop');
          }
        }
        requestAnimationFrame(animate);
      });
    </script>
    </body></html>
    """.replace("__OPTIONS__", options_json)

    components.html(html, height=610, scrolling=False)

st.caption("小提醒：修改上方選項後，輪盤會自動更新。")
