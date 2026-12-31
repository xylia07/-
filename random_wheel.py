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
