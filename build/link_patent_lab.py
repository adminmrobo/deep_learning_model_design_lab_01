# -*- coding: utf-8 -*-
"""특허 연구실(patent_lab)의 가상 제품 「로보 뉴스룸」과 이 연구실 도면을 잇는 상자를 한국어 페이지에 넣는다.

    python3 build/link_patent_lab.py

- 각 도면 페이지: '다른 도면 펼치기'(#next) 바로 앞에 「이 도면이 쓰인 곳」(#inuse) 상자
- 10 감수: 여덟 도면의 쓰임을 한 번에
- 목차: 도면 목록 끝에 '함께 보기' 한 줄
여러 번 돌려도 같은 결과가 되도록 표시 주석 사이를 갈아 끼운다. build.py 로 다시 만든 뒤에도 이 스크립트를 한 번 더 돌린다.
"""
import os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(s, quote=True)
PL = 'https://adminmrobo.github.io/patent_lab/'
PROD = PL + '06_virtual_product_robonewsroom/index.html'
FILES = {'01': ('01_fnn.html', 'DL-01 FNN'), '02': ('02_cnn.html', 'DL-02 CNN'), '03': ('03_rnn.html', 'DL-03 RNN'), '04': ('04_lstm.html', 'DL-04 LSTM'),
         '05': ('05_gru.html', 'DL-05 GRU'), '06': ('06_autoencoder.html', 'DL-06 AE'), '08': ('08_gan.html', 'DL-08 GAN'), '09': ('09_transformer.html', 'DL-09 Transformer')}
USES = {
    '01': [('fnn', '01 주식 기사 생성', '01_stock_article_robot', '평가 지수의 네 재료(명성·이벤트·시장 파급력·테마)를 넣고 "독자가 많이 읽었나"를 맞히도록 배워, 특허가 정하지 않은 비율을 데이터로 정하는 자리')],
    '02': [('cnn', '04 폭염 알림', '04_solar_heatwave', '16×10 구역 폭염 지도를 그림처럼 읽어 이웃 구역의 열섬까지 함께 보는 자리'),
           ('cnn', '05 그림 추천', '05_image_recommend', '그림 속 광고·연령 제한 표지를 찾아 유해 예측값을 내는 기계학습 필터 자리')],
    '03': [('rnn', '03 블록체인 경비원', '03_blockchain_anomaly', '시간 순서로 쌓인 노드 기록(생성량·소요시간·사용량)을 읽는 자리')],
    '04': [('lstm', '02 코인 분석 뉴스', '02_crypto_robot_journalism', '날마다의 키워드 연결 세기·버즈·클릭을 순서대로 읽어 흔들림을 설명하는 지표를 내는 자리'),
           ('lstm', '04 폭염 알림', '04_solar_heatwave', '시간대별 태양광 발전량을 순서대로 읽는 자리')],
    '05': [('lstm', '02 코인 분석 뉴스', '02_crypto_robot_journalism', 'LSTM과 같은 자리를 부품이 적은 GRU로 시험하는 비교 후보')],
    '06': [('ae', '03 블록체인 경비원', '03_blockchain_anomaly', '평소 노드 패턴만으로 배워 두고, 복원이 잘 안 되는(재구성 오차가 큰) 패턴을 수상하다고 보는 보조 탐지 자리')],
    '08': [('gan', '05 그림 추천', '05_image_recommend', '어울리는 그림이 하나도 없을 때만 쓰는 예비 생성 기능(사람 검수 필수)')],
    '09': [('tf', '02 코인 분석 뉴스', '02_crypto_robot_journalism', '"가상 화폐"와 "가상 현실"처럼 문맥으로 뜻을 가리는 공용 문장 분석기 자리'),
           ('tf', '05 그림 추천', '05_image_recommend', '키워드와 긍정·부정 방향성 단어를 뽑고, "감소세가 멈췄다"처럼 뒤집히는 문장을 바로잡는 자리')],
}
NOTE = '<p style="font-size:14px;opacity:.8">로보 뉴스룸은 설명을 위한 가상 제품이며 실제 출시 제품이 아닙니다. 특허 원문은 대부분 모델 종류를 정하지 않아, 모델 선택은 "제품 설계 선택"으로 표시되어 있습니다.</p>'
A, B = '<!-- patent-lab:inuse -->', '<!-- /patent-lab:inuse -->'


def section(body):
    return (A + '\n<section id="inuse"><div class="wrap">\n  <h2><span class="no">▤</span>이 도면이 쓰인 곳 — 특허 연구실 가상 제품</h2>\n'
            '  <div class="memo">' + body + '</div>\n</div></section>\n' + B + '\n')


def put(path, block, anchor):
    s = open(path, encoding='utf-8').read()
    s = re.sub(re.escape(A) + r'.*?' + re.escape(B) + r'\n?', '', s, flags=re.S)
    if anchor not in s:
        print('  ! 자리 못 찾음:', os.path.basename(path)); return
    s = s.replace(anchor, block + anchor, 1)
    open(path, 'w', encoding='utf-8').write(s)
    print('  넣음:', os.path.basename(path))


for n, uses in USES.items():
    rows = ''.join('<li>특허 <a href="%s%s/index.html" target="_blank" rel="noopener">%s</a> 모듈 — %s. <a href="%s#ml-%s" target="_blank" rel="noopener">제품 설계도 C에서 이 자리 보기 ↗</a></li>'
                   % (PL, f, E(p), E(w), PROD, m) for m, p, f, w in uses)
    body = '<p>이 도면은 「특허 연구실」이 박사의 특허 다섯 건을 묶어 만든 <b>가상 서비스 로보 뉴스룸</b>에서 아래 자리에 쓰였습니다.</p><ul>' + rows + '</ul>' + NOTE
    put(os.path.join(ROOT, FILES[n][0]), section(body), '<section id="next">')

rows = ''.join('<li><a href="%s">%s</a> → 특허 %s · %s <a href="%s#ml-%s" target="_blank" rel="noopener">설계도 C ↗</a></li>'
               % (FILES[n][0], FILES[n][1], E(p), E(w), PROD, m) for n in USES for m, p, f, w in USES[n])
body = ('<p>아홉 도면 가운데 여덟 장이 「특허 연구실」의 <a href="' + PROD + '#bp3" target="_blank" rel="noopener">가상 서비스 로보 뉴스룸 — 머신러닝·딥러닝 설계도</a>에 쓰였습니다. '
        '07 DBN은 이 제품에서는 쓰지 않았어요. 모델은 "입력이 표인가, 순서인가, 그림인가"로 골랐습니다.</p><ul>' + rows + '</ul>' + NOTE)
put(os.path.join(ROOT, '10_review.html'), section(body), '<section id="next">')

idx = ('<p class="lead" style="margin-top:18px">🔗 <b>함께 보기:</b> 이 도면들이 실제 서비스 설계에 어떻게 끼워지는지 궁금하면 「특허 연구실」의 '
       '<a href="' + PROD + '#bp3" target="_blank" rel="noopener">가상 제품 로보 뉴스룸 — 머신러닝·딥러닝 설계도</a>를 보세요. '
       'FNN·CNN·RNN·LSTM·GRU·오토인코더·GAN·트랜스포머가 어느 모듈의 어느 자리에 쓰였는지 연결해 두었습니다.</p>\n')
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
s = re.sub(re.escape(A) + r'.*?' + re.escape(B) + r'\n?', '', s, flags=re.S)
i = s.find('<section id="list">'); j = s.find('</div></section>', i)
if i >= 0 and j > 0:
    s = s[:j] + A + '\n' + idx + B + '\n' + s[j:]
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(s); print('  넣음: index.html')
else:
    print('  ! 목차 자리 못 찾음')
