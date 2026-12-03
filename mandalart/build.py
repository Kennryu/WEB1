import json
# 9 blocks (row-major), each 9 cells row-major; index 4 = block goal
B = [
 ["건강상담","자세상담","심리상담","셀프상담","상담","노인상담","가족상담","독서와 AI를 이용한<br>1on1 상담","일기쓰기"],
 ["눈썹정리","머리손질<br>혼자 2번","손톱관리","발음정리","이미지<br>트레이닝","바른자세","자세연습","힘있게 서기","발성연습"],
 ["운전면허","컴활 2급","조리사","전산회계","자격증","건축사","AI 다루기","사회복지사","파워포인트<br>고급까지"],
 ["유튜브 시청","매일 1장<br>책읽기","일주일 3번<br>책쓰기","Atomic Habits<br>영상 시청","공부","책 써보기","법조계<br>영상 시청","painlab<br>유튜브 시청","운동 영상 시청"],
 ["상담","이미지<br>트레이닝","자격증","공부","취업하기","체형교정","절제","돈관리","취미"],
 ["1주일 5일<br>운동 (체형)","횡격막 호흡","뱃살교정을 위한<br>배꼽 연습","스쿼트","체형교정","철봉하기","데드리프트","브릿지","코어운동"],
 ["취침시간 설정","카톡 줄이기","게임 1주일<br>10시간만","식욕 줄이기","절제","SNS 줄이기","명상","요가","요가 수행"],
 ["재테크","저축","앱테크<br>돈 모으기","틈틈이<br>가계부 작성","돈관리","로또<br>1주 1번 사기","하루 1편 경제<br>영상 시청","투자책 읽기","가계부 쓰기"],
 ["스트레칭","꽃 수놓기","바이브 코딩","K리그 시청","취미","Suno로<br>곡 만들기","EDM 배우기","코딩 배우기","낙지 먹기"],
]
HUE = ["#f472b6","#a78bfa","#60a5fa","#34d399","#fbbf24","#22d3ee","#fb923c","#4ade80","#f87171"]
cells=[]
for R in range(9):
  for C in range(9):
    b=(R//3)*3+C//3; i=(R%3)*3+C%3
    txt=B[b][i]
    if b==4:
      col = "#fbbf24" if i==4 else HUE[i]
      cls = "center" if i==4 else "mid"
    else:
      col=HUE[b]; cls = "goal" if i==4 else ""
    cells.append(f'<div class="c {cls}" style="--h:{col};grid-row:{R+1+R//3};grid-column:{C+1+C//3}">{txt}</div>')
html=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1920px;height:1080px;background:radial-gradient(ellipse at 50% 40%,#1e2235 0%,#0d0f17 75%);font-family:'Noto Sans KR',sans-serif;color:#e8eaf2;overflow:hidden;display:flex;flex-direction:column;padding:22px 28px 26px}}
header{{display:flex;justify-content:space-between;align-items:baseline;height:46px;margin-bottom:14px;padding:0 4px}}
h1{{font-size:30px;font-weight:900;letter-spacing:2px}} h1 span{{color:#fbbf24}}
.meta{{font-size:18px;color:#8a90a8;font-weight:600}}
.g{{flex:1;display:grid;grid-template-columns:repeat(3,1fr) 8px repeat(3,1fr) 8px repeat(3,1fr);grid-template-rows:repeat(3,1fr) 6px repeat(3,1fr) 6px repeat(3,1fr);gap:6px;position:relative}}
.c{{display:flex;align-items:center;justify-content:center;text-align:center;font-size:19px;line-height:1.3;font-weight:600;border-radius:10px;
   background:color-mix(in srgb,var(--h) 9%,#151824);border:1px solid color-mix(in srgb,var(--h) 28%,transparent);padding:4px 8px;word-break:keep-all}}
.c.goal{{background:color-mix(in srgb,var(--h) 30%,#151824);border:2px solid var(--h);font-size:24px;font-weight:800;color:#fff}}
.c.mid{{background:color-mix(in srgb,var(--h) 22%,#151824);border:2px solid color-mix(in srgb,var(--h) 70%,transparent);font-size:24px;font-weight:800;color:#fff}}
.c.center{{background:linear-gradient(135deg,#fbbf24,#f59e0b);color:#1a1300;font-size:32px;font-weight:900;border:none;box-shadow:0 0 40px #fbbf2466}}
.g:before,.g:after{{content:"";position:absolute;pointer-events:none}}
</style></head><body>
<header><h1>MANDALART <span>·</span> 만다라트 계획표</h1><div class="meta">2026. 12. 3 &nbsp;|&nbsp; 전민성</div></header>
<div class="g">{"".join(cells)}</div></body></html>'''
open("mandalart.html","w").write(html)
