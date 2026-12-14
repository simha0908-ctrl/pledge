# 폰용 index.html → 출력용 HTML(A4) → PDF. 사용: python3 build_print.py <저장소> <출력폴더>. GitHub에는 올리지 않음
import re,sys,os
src=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '.'
s=open(os.path.join(src,'index.html'),encoding='utf-8').read()
s=re.sub(r'<meta name="viewport"[^>]*>','<meta name="viewport" content="width=840">',s)
s=s.replace('<title>광주전남지부 지부위원장 공약집</title>','<title>광주전남지부 지부위원장 공약집 (출력용 A4)</title>')
css='''
/* 출력용 A4: 화면에서도 A4 폭 종이로, 인쇄 시 공약마다 새 페이지 */
html{background:#d8dbe2}
body{width:210mm;margin:24px auto;background:#fff;box-shadow:0 8px 30px rgba(0,0,0,.2);font-size:10.5pt;line-height:1.6;overflow:visible}
.cover,.rep,.rep+h2,.rep+h2+.lead,.after,.toc a b,h2 .no,th,td,.timeline b,.timeline div,.bio,.bio .photo,h2 .tag{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.cover{padding:16mm 16mm 10mm}.doc{padding:8mm 16mm 14mm}.cover .in,.doc{max-width:none}
.cover .slogan{font-size:30pt}.name{font-size:30pt!important}.cv{grid-template-columns:minmax(0,1fr) 38mm}
h2{font-size:17pt}table{font-size:10pt;margin:10px 0}td:first-child{width:26%}th{padding:7px 12px}td{padding:7px 12px}
h3{margin:18px 0 6px}
tr,.after,.timeline,.bio{break-inside:avoid}
.repbox,#p2,#p3,#p4,#plan{break-before:page}#plan{margin-top:0!important}#p4,#p4+.lead,#p4+.lead+table{break-after:avoid}
.repbox{margin-top:0}#p2,#p3,#p4,#plan{margin-top:0;border-top:0;padding-top:0}
.toc{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:3mm;margin-top:7mm}.toc a{font-size:11.5pt;padding:2.6mm 4mm;display:flex;align-items:center;gap:2.5mm}.toc a b{margin:0;flex:none}
.cover{padding:11mm 16mm 7mm!important}.cover .slogan{font-size:27pt!important}.toc{margin-top:5mm!important}.toc a{padding:2mm 4mm!important}.cv{grid-template-columns:minmax(0,1fr) 30mm!important}.doc>h2:first-child{margin-top:0}.doc p{margin:0 0 2.2mm}
.kv{font-size:10pt!important;margin:6px 0}.kv th{padding:5px 12px!important;font-size:9.5pt!important}.kv td{padding:5px 12px!important}
.ptip{margin:0;font:13px/1.5 system-ui,sans-serif;color:#3b4252;text-align:center;padding:8px;background:#eef0f4}
@page{size:A4;margin:12mm 0}@page :first{margin-top:0}
@media print{.toc{display:grid!important}html{background:#fff}body{width:auto;margin:0;box-shadow:none}.ptip{display:none}}
.cover .in{display:grid;grid-template-columns:minmax(0,1fr) 38mm;column-gap:8mm}.cover .kicker{grid-column:1/-1}.cover h1{grid-column:1;margin:5mm 0 3mm!important}.cv{display:contents!important}.cv>div:first-child{grid-column:1}.cphoto{grid-column:2;grid-row:2/4;align-self:stretch;width:100%!important;aspect-ratio:auto!important;margin:6.2mm 0 1mm}.cover .role{margin-bottom:0}
/* 2쪽(공약 1), 5쪽(공약 4) 하단 여백 메우기 (2026-12-09) */
.repbox+table{font-size:11.5pt!important}.repbox+table td{padding:19px 12px!important}.repbox~h3{margin-top:14mm!important}.repbox~.tfcards{margin-top:6mm!important}.repbox~.tfcards li{min-height:40mm;padding:6mm 4mm 8mm!important}.repbox~.tfcards .tx{font-size:11pt!important}.repbox~.tfcards+.after{margin-top:14mm!important}
#p4+.lead{font-size:12pt!important;line-height:1.8!important}#p4+.lead+table{font-size:12pt!important;margin-top:6mm!important}#p4+.lead+table td{padding:27px 12px!important;line-height:1.8!important}#p4+.lead+table+.after{margin-top:18mm!important;padding:7mm 6mm!important}
/* 6쪽(일정표, 맺음말) 여백 메우기 (2026-12-09): 일정표 2x2 카드로 크게 */
#plan~.fine{font-size:11.5pt!important}.plancards{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:5mm!important;margin-top:6mm!important}.plancards li{padding:6mm 6mm 7mm!important;min-height:52mm}.plancards b{font-size:15pt!important;margin-bottom:3mm!important}.plancards .tx{font-size:12pt!important;line-height:1.8!important}.plancards+p{font-size:11.5pt!important;margin-top:5mm!important}
.close{margin-top:12mm!important}.close .big{font-size:19pt!important;margin:4mm 0 5mm!important}.close p{font-size:12pt!important;line-height:1.8!important}
/* 글씨 키움 (2026-12-09): 본문 10.5→11pt, 표 10→10.5pt. 공약 3 표는 한 쪽에 맞추려 10pt 유지 */
body{font-size:11pt!important}table{font-size:10.5pt!important}.lead{font-size:11pt!important}#p3+.lead+table{font-size:10pt!important}.bio{padding:12px!important;gap:12px!important}.bio dl{gap:4px 12px!important}
/* ===== 2026-12-14 4쪽 구성(일정표 삭제): 아래 규칙이 위의 6쪽용 규칙을 덮어씀 ===== */
/* 4쪽 시안 v4: 1쪽 표지+출마의 변+약력 / 2쪽 공약 1 / 3쪽 공약 2+3 / 4쪽 공약 4+맺음말 */
#p3{break-before:auto!important;margin-top:9mm!important}#p4{break-before:page!important}
/* 공약 1: 한 쪽에 여유 있게 */
.repbox+table{font-size:11pt!important}.repbox+table td{padding:12px 12px!important;line-height:1.7!important}.repbox~h3{margin-top:12mm!important}.repbox~.tfcards{margin-top:5mm!important}.repbox~.tfcards li{min-height:34mm!important;padding:5mm 4mm 6mm!important}.repbox~.tfcards .tx{font-size:10.5pt!important}.repbox~.tfcards+.after{margin-top:12mm!important;padding:6mm 6mm!important}
/* 공약 2, 3: 한 쪽 */
#p2+.lead+table td,#p3+.lead+table td{padding:6px 12px!important;line-height:1.55!important}#p2+.lead+table,#p3+.lead+table{font-size:10pt!important}
#p2+.lead+table+.after,#p3+.lead+table+.after{margin-top:4mm!important;padding:3mm 5mm!important}
/* 공약 4 + 맺음말 */
#p4+.lead{font-size:11pt!important;line-height:1.6!important}#p4+.lead+table{font-size:10.5pt!important;margin-top:6px!important}#p4+.lead+table td{padding:9px 12px!important;line-height:1.6!important}#p4+.lead+table+.after{margin-top:5mm!important;padding:4mm 5mm!important}
.close{margin-top:12mm!important}
#p3{margin-top:6mm!important}#p2+.lead+table td,#p3+.lead+table td{padding:4px 12px!important;line-height:1.5!important}#p2~hr.sec{margin:4mm 0!important}
/* v5: 3쪽 덜어낸 만큼 간격 다시 넓힘 */
#p3{margin-top:10mm!important}#p2+.lead+table td,#p3+.lead+table td{padding:7px 12px!important;line-height:1.6!important}#p2~hr.sec{margin:6mm 0!important}#p2+.lead+table+.after,#p3+.lead+table+.after{margin-top:5mm!important;padding:4mm 5mm!important}
#p3{margin-top:8mm!important}#p2+.lead+table td,#p3+.lead+table td{padding:6px 12px!important;line-height:1.55!important}#p2~hr.sec{margin:5mm 0!important}
#p3{margin-top:12mm!important;padding-top:6mm!important}
/* ===== 2026-12-14 홍보물 통합 4쪽: 출력본 = 홍보물 1쪽 + 이 파일 2~4쪽. 공약 순서 듣습니다, 바꿉니다 ===== */
/* 시안: 듣습니다 + 바꿉니다 한 쪽, 행동합니다 한 쪽, 지킵니다 + 맺음말 한 쪽 */
.repbox{break-before:auto!important;margin-top:7mm!important}
#p2{break-before:auto!important}
#p3{break-before:page!important;margin-top:0!important;padding-top:0!important}
#p4{break-before:page!important}
#p1+.lead+table{font-size:10pt!important}
#p1+.lead+table td{padding:5px 12px!important;line-height:1.5!important}
#p1+.lead+table+.after{margin-top:4mm!important;padding:3mm 5mm!important}
.repbox+table{font-size:10pt!important}
.repbox+table td{padding:5px 12px!important;line-height:1.5!important}
.repbox~h3{margin-top:5mm!important}
.repbox~.tfcards{margin-top:3mm!important}
.repbox~.tfcards li{min-height:0!important;padding:3mm 4mm 3mm!important}
.repbox~.tfcards .tx{font-size:10pt!important}
.repbox~.tfcards+.after{margin-top:4mm!important;padding:3mm 5mm!important}
#p3+.lead+table{font-size:11pt!important;margin-top:6mm!important}
#p3+.lead+table td{padding:14px 12px!important;line-height:1.75!important}
#p3+.lead+table+.after{margin-top:10mm!important;padding:6mm 6mm!important}
/* 3쪽, 4쪽 바뀌면 박스: 라벨을 위로, 글 폭 넓게 */
#p3+.lead+table+.after,#p4+.lead+table+.after{display:block!important}
#p3+.lead+table+.after>b,#p4+.lead+table+.after>b{display:inline-block!important;margin:0 0 2.5mm!important}
#p3+.lead+table+.after>span,#p4+.lead+table+.after>span{display:block!important}
/* 공개 페이지 첫머리 홍보물(iframe)은 출력에서 빼고, 홍보물 PDF를 따로 앞에 붙임 */
.fly{display:none!important}@page :first{margin-top:12mm}.doc>h2:first-child{margin-top:0!important}
'''
s=s.replace('</style>',css+'</style>',1)
s=s.replace('<body>','<body>\n<p class="ptip">출력용 A4 (인쇄할 때 용지 A4, 배경 그래픽 켜기)</p>',1)
os.makedirs(out,exist_ok=True)
open(os.path.join(out,'print.html'),'w',encoding='utf-8').write(s)
