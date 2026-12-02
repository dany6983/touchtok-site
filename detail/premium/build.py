#!/usr/bin/env python3
# 터치톡 상세페이지 프리미엄판 — 860px HTML → 이미지 조각
import sys, os
R = '/home/claude/touchtok-site/img/'
P = R + 'p/'
VAR = sys.argv[1] if len(sys.argv) > 1 else '12'   # '12' = 12개월(33번) / '3' = 3개월(34번)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:860px;font-family:Pretendard,sans-serif;color:#2b1a20;word-break:keep-all;-webkit-font-smoothing:antialiased;background:#fff}
section{width:860px;position:relative;overflow:hidden}
img{display:block;width:100%}
.pad{padding:120px 72px}
.ey{font-size:17px;font-weight:600;letter-spacing:.16em;color:#c0627c;text-transform:uppercase}
h2{font-size:58px;line-height:1.16;letter-spacing:-.045em;font-weight:600;margin:20px 0 22px}
h2 em{font-style:normal;color:#b5476a}
.sub{font-size:25px;line-height:1.65;color:#7b6068;font-weight:400}
.ctr{text-align:center}
.note{font-size:15px;line-height:1.6;color:#a08a91;margin-top:20px}
.ivory{background:#fbf4f2}
.blush{background:#f7e6ea}
.dark{background:#1d1418;color:#f6ecee}
.dark .sub{color:#c9b3ba}.dark .note{color:#8f7a81}
.over{position:absolute;left:0;right:0;text-align:center;padding:0 60px}
.legal{background:#fff;border-bottom:1px solid #f0dcdf;text-align:center;font-size:16px;line-height:1.6;color:#5b4249;padding:18px 40px}
.hero h1{font-size:74px;line-height:1.1;letter-spacing:-.05em;font-weight:600}
.hero .sub{color:#6b4f57}
.stats{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;padding:64px 40px;gap:10px}
.stats b{display:block;font-size:46px;font-weight:600;letter-spacing:-.03em;color:#b5476a}
.stats span{font-size:19px;color:#7b6068}
.chk{list-style:none;margin-top:40px}
.chk li{font-size:24px;line-height:1.5;padding:22px 0;border-bottom:1px solid #ecd6db;color:#4a3239}
.chk li::before{content:"—";color:#c0627c;margin-right:14px}
.box3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}
.box3 div{background:#fff;border-radius:24px;padding:30px 20px;text-align:center}
.box3 b{display:block;font-size:40px;font-weight:600;color:#b5476a;letter-spacing:-.03em}
.box3 h3{font-size:21px;font-weight:600;margin:8px 0 4px}
.box3 p{font-size:17px;color:#7b6068}
.steps{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px}
.steps div{background:#fff;border-radius:24px;padding:28px}
.steps i{font-style:normal;font-size:15px;font-weight:600;letter-spacing:.14em;color:#c0627c}
.steps h3{font-size:25px;font-weight:600;margin:8px 0 6px;letter-spacing:-.02em}
.steps p{font-size:18px;color:#7b6068;line-height:1.5}
.modes{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:40px}
.modes img{border-radius:18px;aspect-ratio:9/16;object-fit:cover}
.mlist{margin-top:30px}
.mlist div{display:grid;grid-template-columns:150px 1fr;gap:16px;padding:20px 0;border-bottom:1px solid #ecd6db}
.mlist b{font-size:19px;font-weight:600;letter-spacing:.06em;color:#b5476a}
.mlist b small{display:block;font-size:14px;font-weight:500;letter-spacing:0;color:#a08a91;margin-top:4px}
.mlist h3{font-size:21px;font-weight:600;margin-bottom:4px}
.mlist p{font-size:17px;line-height:1.55;color:#7b6068}
.nums{display:grid;grid-template-columns:repeat(4,1fr);text-align:center;margin-top:44px;border-top:1px solid #ecd6db;border-bottom:1px solid #ecd6db;padding:30px 0}
.nums b{display:block;font-size:36px;font-weight:600;color:#b5476a;letter-spacing:-.03em}
.nums span{font-size:16px;color:#7b6068}
.tags{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:26px}
.tags span{font-size:17px;padding:9px 18px;border-radius:999px;background:#fff;color:#8a5a68}
.func{background:#fff;border-radius:28px;padding:36px;margin-top:40px;text-align:center}
.func h3{font-size:22px;font-weight:600}
.func .two{display:grid;grid-template-columns:1fr 1fr;margin-top:24px}
.func .two b{display:block;font-size:52px;font-weight:600;color:#b5476a;letter-spacing:-.03em}
.func .two span{font-size:18px;color:#7b6068;line-height:1.5}
.dlv{margin-top:40px}
.dlv div{display:grid;grid-template-columns:150px 1fr;padding:24px 0;border-bottom:1px solid #ecd6db;align-items:baseline}
.dlv b{font-size:22px;font-weight:600;color:#b5476a}
.dlv p{font-size:20px;line-height:1.55}
.terms{margin-top:28px;background:#fff;border-radius:22px;padding:26px 30px;font-size:18px;line-height:1.7;color:#4a3239}
.terms b{display:block;font-size:19px;margin-bottom:6px}
.price{margin-top:44px;border-radius:28px;background:#fff;padding:40px;text-align:center}
.price .l{font-size:19px;color:#7b6068}
.price .v{font-size:56px;font-weight:600;letter-spacing:-.03em;margin:6px 0}
.price .v small{font-size:26px}
.price .v .off{font-size:28px;color:#c0627c;margin-right:12px;vertical-align:middle}
.price .o{font-size:18px;color:#a08a91;text-decoration:line-through}
.perk{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:26px}
.perk div{background:#fbf4f2;border-radius:18px;padding:18px 10px;font-size:17px;line-height:1.45;color:#4a3239}
.perk b{display:block;font-size:19px;margin-bottom:2px}
.how{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px}
.how div{border:1px solid #ecd6db;border-radius:24px;padding:28px}
.how i{font-style:normal;display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#b5476a;color:#fff;font-weight:600;font-size:18px}
.how h3{font-size:23px;font-weight:600;margin:14px 0 6px}
.how p{font-size:18px;color:#7b6068;line-height:1.5}
.tips{margin-top:26px;font-size:18px;line-height:1.8;color:#7b6068;text-align:center}
.qa div{padding:28px 0;border-bottom:1px solid #ecd6db}
.qa h3{font-size:23px;font-weight:600}
.qa h3::before{content:"Q. ";color:#c0627c}
.qa p{font-size:19px;line-height:1.6;color:#7b6068;margin-top:8px}
table{width:100%;border-collapse:collapse;margin-top:36px;font-size:18px}
th,td{text-align:left;padding:16px 10px;border-bottom:1px solid #ecd6db;vertical-align:top;line-height:1.5}
th{width:200px;color:#7b6068;font-weight:500}
.fine{font-size:15px;line-height:1.75;color:#8f7a81;margin-top:26px}
"""

def sec(cls, body, sid=''):
    return f'<section class="{cls}" id="{sid}">{body}</section>\n'

S = []
S.append(sec('legal', '[안내] 본 제품은 질병의 예방 및 치료를 위한 의료기기가 아니며, 일상적인 피부 미용 관리를 지원하는 일반 피부 미용기기(공산품)입니다.'))
# 1 히어로
S.append(sec('hero blush', f'''<div class="ctr" style="padding:110px 60px 70px"><p class="ey">Touch Tok · PDRN Homecare</p><h1 style="margin-top:22px">기기 하나로,<br>다섯 가지 홈케어.</h1>
<p class="sub" style="margin-top:22px">디바이스 · PDRN 마스크팩 · PDRN 수딩 겔<br>저녁 10분, 버튼 하나로.</p></div>
<img src="{P}p7.webp" style="height:1000px;object-fit:cover;object-position:center 60%">'''))
S.append(sec('ivory', '''<div class="stats"><div><b>5 · 5</b><span>5가지 모드 · 5단계 강도</span></div><div><b>96장</b><span>PDRN 100ppm 마스크팩</span></div><div><b>12개</b><span>PDRN 수딩 겔 200g</span></div></div>''' if VAR=='12' else
 '''<div class="stats"><div><b>5 · 5</b><span>5가지 모드 · 5단계 강도</span></div><div><b>PDRN</b><span>100ppm 마스크팩</span></div><div><b>PDRN</b><span>수딩 겔 200g</span></div></div>'''))
# 2 로즈골드
S.append(sec('', f'''<img src="{P}p1.webp" style="height:1000px;object-fit:cover">
<div class="over" style="bottom:80px;color:#fff;text-shadow:0 2px 30px rgba(60,20,30,.5)"><h2 style="color:#fff;margin:0">로즈골드 헤드.</h2><p class="sub" style="color:#fff">헤드 부분 금 도금 · 손끝에 닿는 순간까지 아름답게</p></div>'''))
# 3 공감
S.append(sec('pad ivory', '''<p class="ey">Your evening</p><h2>혹시 나도<br>이런 저녁인가요?</h2>
<ul class="chk"><li>마스크팩 붙이고 손으로만 톡톡, 그게 끝이었다</li><li>관리샵 예약할 시간은 없는데 루틴은 챙기고 싶다</li><li>첫 뷰티 디바이스, 뭘 사야 할지 막막하다</li><li>기기·마스크·겔을 따로따로 사는 게 번거롭다</li></ul>
<p class="sub" style="margin-top:44px;color:#2b1a20;font-size:30px;font-weight:600;letter-spacing:-.03em">그래서 한 상자에 담았어요.<br><em style="font-style:normal;color:#b5476a">기기 + 마스크 + 겔.</em></p>'''))
# 4 구성
box_items = ('''<div><b>1</b><h3>터치톡 디바이스</h3><p>5모드 · 5단계 강도</p></div><div><b>96장</b><h3>PDRN 마스크팩</h3><p>8장 × 12박스</p></div><div><b>12개</b><h3>PDRN 수딩 겔</h3><p>200g × 12개</p></div>''' if VAR=='12' else
 '''<div><b>1</b><h3>터치톡 디바이스</h3><p>5모드 · 5단계 강도</p></div><div><b>PDRN</b><h3>마스크팩</h3><p>1박스 8장</p></div><div><b>PDRN</b><h3>수딩 겔</h3><p>1개 200g</p></div>''')
S.append(sec('blush', f'''<img src="{P}p11.webp" style="height:640px;object-fit:cover"><div class="pad" style="padding-top:80px"><p class="ey">What's in the box</p><h2>함께 쓰도록 만든<br>세 가지.</h2><div class="box3">{box_items}</div><p class="note ctr">AI 연출 이미지 · 구성 수량은 상품 옵션을 확인하세요.</p></div>'''))
# 5 루틴
S.append(sec('ivory', f'''<img src="{P}p2.webp" style="height:1000px;object-fit:cover;object-position:center 30%"><div class="pad" style="padding-top:80px"><p class="ey">My 10-min routine</p><h2>하루의 끝,<br>나를 위한 <em>10분.</em></h2>
<div class="steps"><div><i>STEP 01</i><h3>깨끗하게 세안</h3><p>물기는 톡톡 닦아 주세요</p></div><div><i>STEP 02</i><h3>마스크팩</h3><p>앰플 25g 세미겔 시트를 얼굴에</p></div><div><i>STEP 03</i><h3>마스크 위에 터치톡</h3><p>MASK 모드로 마스크 위를 부드럽게</p></div><div><i>STEP 04</i><h3>겔로 마무리</h3><p>남은 앰플 흡수 후 수딩 겔로</p></div></div>
<p class="note ctr">AI 연출 이미지입니다. 기기 모드와 시간은 기기 설명서를 따르세요.</p></div>'''))
# 6 5모드
S.append(sec('pad', f'''<p class="ey ctr">5 Modes</p><h2 class="ctr">버튼 하나로,<br>다섯 가지 모드.</h2><p class="sub ctr">클렌징부터 쿨링까지 · 강도는 5단계</p>
<div class="modes">{''.join(f'<img src="{R}mode-{m}.jpg">' for m in ['clean','mask','lifting','eyecare','cool'])}</div>
<div class="mlist">
<div><b>CLEAN<small>온열 · 이온</small></b><div><h3>클렌징 모드</h3><p>42℃ 온열과 이온 모드로 세안 후 남은 잔여물·각질 클렌징 케어를 돕습니다</p></div></div>
<div><b>MASK<small>EMS · 이온</small></b><div><h3>마스크 모드</h3><p>마스크팩 위에서 쓰는 모드. 화장품 흡수를 돕습니다</p></div></div>
<div><b>TENSION<small>RF · EMS</small></b><div><h3>탄력 관리 모드</h3><p>RF 고주파와 EMS 미세전류로 페이스 탄력 관리를 돕습니다. 주 2~3회 권장</p></div></div>
<div><b>EYE CARE<small>저강도 케어</small></b><div><h3>아이케어 모드</h3><p>섬세한 눈가 피부를 위해 강도를 조절해 눈가 탄력 관리를 돕습니다</p></div></div>
<div><b>COOL<small>TEC 냉각</small></b><div><h3>쿨링 모드</h3><p>TEC 냉각으로 피부 열감 완화와 일시적 모공 조임을 돕습니다</p></div></div>
</div><p class="note ctr">AI 연출 이미지입니다. 사용감에는 개인차가 있습니다.</p>'''))
# 7 마스크
S.append(sec('blush', f'''<img src="{P}p3.webp" style="height:1000px;object-fit:cover"><div class="pad" style="padding-top:80px"><p class="ey">PDRN Mask Pro</p><h2>한 장에 앰플 25g,<br>탱글한 <em>세미겔</em> 마스크.</h2>
<p class="sub">앰플 한 병 분량을 시트에 그대로 담았어요.<br>터치톡 MASK 모드와 함께 쓰도록 만들었습니다.</p>
<div class="nums"><div><b>25g</b><span>장당 앰플</span></div><div><b>8장</b><span>1박스</span></div><div><b>10분</b><span>붙이는 시간</span></div><div><b>주 2~3회</b><span>권장</span></div></div>
<div class="tags"><span>#수분충전</span><span>#보습</span><span>#피부결정돈</span><span>#연어추출물PDRN</span></div>
<p class="note ctr">AI 연출 이미지 · 성분 설명은 원료 특성에 한하며 제품의 효능·효과를 의미하지 않습니다. 개인차가 있을 수 있습니다.</p></div>'''))
# 8 겔
S.append(sec('ivory', f'''<img src="{P}p4.webp" style="height:1000px;object-fit:cover"><div class="pad" style="padding-top:80px"><p class="ey">PDRN Booster Soothing Gel</p><h2>바르는 순간 쿨링,<br><em>2중 기능성</em> 수딩 겔.</h2>
<p class="sub">터치톡 쓸 땐 부스터 겔로, 평소엔 진정 겔로.<br>얼굴부터 바디까지 200g 넉넉하게.</p>
<div class="func"><h3>식약처 기능성화장품 보고 완료 · 미백 · 주름개선 2중 기능성</h3><div class="two"><div><b>2%</b><span>나이아신아마이드<br>피부 미백에 도움</span></div><div><b>0.04%</b><span>아데노신<br>피부 주름 개선에 도움</span></div></div>
<p class="note">보고일 2026.06.08 · 제조국 대한민국<br>기능성 표시는 식약처에 보고된 효능·효과 범위 안에서만 표기합니다. 사용 효과는 개인차가 있을 수 있습니다.</p></div>
<div class="nums" style="grid-template-columns:repeat(3,1fr)"><div><b>쿨링</b><span>시원한 사용감</span></div><div><b>부스터</b><span>디바이스와 함께</span></div><div><b>200g</b><span>얼굴 · 바디</span></div></div><p class="note ctr">AI 연출 이미지</p></div>'''))
# 9 실크 문장
S.append(sec('', f'''<img src="{P}p8.webp" style="height:640px;object-fit:cover;object-position:62% center"><div style="position:absolute;left:64px;top:50%;transform:translateY(-50%);font-size:40px;line-height:1.35;letter-spacing:-.035em;font-weight:600;color:#3a2228">매일 손에 쥐는 것이라면,<br>아름다워야 하니까.</div>'''))
# 10 배송·가격
if VAR == '12':
    dlv = '''<h2>받는 방식도<br>내 마음대로.</h2><p class="sub">12개월 패키지 · 발송 기간은 상품 옵션에서 선택</p>
<div class="dlv"><div><b>첫 배송</b><p>디바이스 + 마스크 3박스 + 겔 3개<br><span style="color:#7b6068;font-size:17px">마스크팩 1박스 8장 · 수딩 겔 1개 200g · 첫 상자부터 바로 루틴 시작</span></p></div>
<div><b>3개월</b><p>마스크 3박스(24장) + 겔 3개</p></div><div><b>6개월</b><p>마스크 6박스(48장) + 겔 6개</p></div><div><b>12개월</b><p>마스크 12박스(96장) + 겔 12개</p></div></div>
<div class="terms"><b>중도 해지 안내</b>· 3개월 미만 해지 399,000원<br>· 3개월 이상 12개월 미만 해지 200,000원<br>· 12개월 이용 완료 시 위약금 없음</div>
<div class="price"><p class="l">12개월 구독 패키지 · 터치톡 올인원 패스</p><p class="v"><span class="off">15%</span>406,980<small>원</small></p><p class="o">소비자가 478,800원</p>
<div class="perk"><div><b>1년 무상 A/S</b>디바이스 기준</div><div><b>무료배송</b>5만원 이상 구매 시</div><div><b>매직고데기 증정</b>선착순 100명 · 소진 시 종료</div></div></div>'''
else:
    dlv = '''<h2>3개월,<br>가볍게 시작.</h2><p class="sub">발송 구성과 해지·환불 조건은 상품 옵션과 공식몰 안내를 따릅니다.</p>
<div class="price"><p class="l">3개월 구독 패키지</p><p class="v"><span class="off">35%</span>129,000<small>원</small></p><p class="o">소비자가 199,000원</p>
<div class="perk"><div><b>1년 무상 A/S</b>디바이스 기준</div><div><b>무료배송</b>5만원 이상 구매 시</div><div><b>고객센터</b>1800-6825<br>평일 10~17시</div></div></div>'''
S.append(sec('pad blush', '<p class="ey">Delivery & Price</p>' + dlv))
# 11 사용법
S.append(sec('pad', '''<p class="ey ctr">How to use</p><h2 class="ctr">처음이어도<br>어렵지 않아요.</h2>
<div class="how"><div><i>1</i><h3>세안 후 물기 정리</h3><p>깨끗하게 세안하고 물기를 톡톡 닦아 주세요</p></div><div><i>2</i><h3>전원 켜고 모드 선택</h3><p>전원 버튼을 길게 눌러 켜고, MODE 버튼으로 모드를 골라요</p></div><div><i>3</i><h3>강도 맞추기</h3><p>LEVEL 버튼으로 1~5단계 중 편한 강도로</p></div><div><i>4</i><h3>전원 끄고 마무리</h3><p>관리 후 전원을 끄고 수딩 겔로 마무리해요</p></div></div>
<p class="tips">처음엔 1단계부터 시작하세요 · 눈가는 EYE CARE 모드로만 사용하세요<br>충전은 Type-C · 완충 약 3~4시간</p>'''))
# 12 FAQ
S.append(sec('pad ivory', '''<p class="ey">Q&amp;A</p><h2>자주 묻는 질문</h2><div class="qa">
<div><h3>마스크팩이나 겔만 따로 써도 되나요?</h3><p>네. 마스크팩과 수딩 겔은 기기 없이 단독으로도 사용할 수 있어요.</p></div>
<div><h3>얼마나 자주 쓰면 좋을까요?</h3><p>마스크팩은 주 2~3회, 10분 정도를 권장해요. 기기 모드와 시간은 설명서를 따라 주세요.</p></div>
<div><h3>한 번 충전하면 얼마나 쓰나요?</h3><p>2600mAh 배터리로 최대 10시간 사용할 수 있어요. Type-C로 약 3~4시간이면 완충돼요.</p></div>
<div><h3>A/S는 어떻게 받나요?</h3><p>디바이스는 1년 무상 A/S를 제공해요. 고객센터로 문의해 주세요.</p></div></div>'''))
# 13 제품 정보
S.append(sec('pad', '''<p class="ey">Information</p><h2>제품 정보</h2><table>
<tr><th>제품명</th><td>터치톡 디바이스 (LED · RF · EMS 피부 관리기)</td></tr><tr><th>KC 적합등록</th><td>R-R-PNE-SM40R</td></tr>
<tr><th>제조사</th><td>디바이스 - 중국 / 수딩 겔·마스크팩 - (주)바로코스메틱</td></tr><tr><th>판매자</th><td>(주)피엔엘에코</td></tr>
<tr><th>재질</th><td>ABS+PC, 헤드 부분 금 도금</td></tr><tr><th>강도 조절</th><td>1~5단계</td></tr><tr><th>작동 전압</th><td>3.7V</td></tr>
<tr><th>배터리 / 사용 시간</th><td>2600mAh / 최대 10시간</td></tr><tr><th>충전</th><td>Type-C · 3~4시간</td></tr>
<tr><th>제품 크기</th><td>45×50×180mm</td></tr><tr><th>패키지 크기</th><td>320×260×132mm</td></tr></table>
<p class="fine">* 사용 방법에 따라 헤드 부분 금 도금이 벗겨질 수 있으나, 기능에는 문제가 없습니다.<br>* 본 제품은 의료기기가 아닌 공산품(전기 피부미용기기)입니다. 화장품 흡수를 돕고 일상적인 피부 미용 관리를 지원하는 용도이며, 질병의 예방 및 치료와는 무관합니다.<br>* 제품 사용에 따른 피부 반응 및 만족도는 개인의 피부 특성과 사용 환경에 따라 차이가 있을 수 있습니다.<br>* 상세페이지의 인물·연출 이미지는 AI로 만든 연출 이미지입니다.</p>'''))
# 14 끝
S.append(sec('dark', f'''<div class="ctr" style="padding:110px 60px 70px"><h2 style="color:#fff;margin:0">오늘 저녁부터,<br>터치톡 하는 10분.</h2>
<p class="sub" style="font-size:20px;margin-top:20px">터치톡 본사 공식 판매처에서 구매한 제품만 고객서비스가 보장됩니다</p></div><img src="{P}p6.webp" style="height:640px;object-fit:cover">'''))

html = f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>'
out = os.path.dirname(os.path.abspath(__file__)) + f'/tt_{VAR}.html'
open(out, 'w', encoding='utf-8').write(html)
print(out)
