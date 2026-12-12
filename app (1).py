"""문학 속 또 다른 나 — 현대문학. 실행: streamlit run app.py"""
from html import escape
import streamlit as st


def character(name, title, values, color, symbol, story, match, reflect, recommend):
    return dict(name=name, title=title, values=values, color=color, symbol=symbol,
                story=story, match=match, reflect=reflect, recommend=recommend)


def question(title, scene, prompt, options, mapping, palette):
    return dict(title=title, scene=scene, prompt=prompt, options=list(zip(options, mapping)), palette=palette)

# ── 1. 작품, 결과 인물, 질문 데이터: 내용과 색상은 여기서 수정 ──
BOOKS = {
    'almond': {
        'name':'아몬드', 'author':'손원평', 'english':'ALMOND',
        'theme':'나는 다른 사람의 마음을 어떤 방식으로 이해하는 사람일까?',
        'intro':'감정을 인식하는 데 어려움을 겪는 윤재와 서로 다른 방식으로 감정을 경험하고 표현하는 주변 인물들의 이야기다. 서로의 차이를 알아 가는 과정에서 감정과 공감의 의미를 생각해 본다.',
        'palette':('#41566A','#192A35','#C8D5E0','almond'),
        'characters':{
            'yunjae':character('선윤재','세상을 관찰하는 사색가','관찰, 이해, 탐구','#8196AD','◈',
                '윤재는 다른 사람의 감정을 쉽게 알아차리지 못하지만, 주변의 행동과 상황을 살피며 자신이 이해하지 못했던 감정을 알아 간다. 그의 이야기는 감정을 느끼는 방식과 타인을 이해하려는 노력이 반드시 같지는 않다는 점을 생각하게 한다.',
                '감정이나 행동의 이유를 관찰하고 낯선 관점을 차근차근 이해하려는 선택에 공감했다.',
                '친구의 감정을 바로 이해하기 어려울 때, 어떤 질문이나 행동으로 마음을 알아 갈 수 있을까?',
                '『아몬드』에서 윤재가 곤이와 가까워지며 다른 사람의 감정을 알아 가는 장면을 읽어 보자. 감정을 이해하는 것과 상대를 존중하는 것이 어떻게 연결되는지 생각해 보아도 좋다.'),
            'goni':character('곤이','마음속에 깊은 감정을 품은 사람','진정성, 인정, 유대','#BD6969','◆',
                '곤이는 타인이 자신을 바라보는 시선에 민감하고 자신의 마음을 표현하는 데 어려움을 겪는다. 윤재와의 관계를 통해 겉으로 드러나는 태도와 그 안의 감정이 다를 수 있음을 보여 준다.',
                '진심을 이해받고 속마음을 나누는 관계의 의미에 주목했다.',
                '이해받고 싶은 마음을 상대에게 부담을 주지 않으면서 어떻게 표현할 수 있을까?',
                '『아몬드』에서 윤재와 곤이가 서로를 알아 가는 장면을 중심으로 읽어 보자. 『파과』에서 과거의 경험과 인정받고 싶은 마음이 현재의 관계에 미치는 영향과도 비교해 볼 수 있다.'),
            'dora':character('도라','자신만의 방향으로 나아가는 사람','자유, 열정, 자기표현','#E5BD62','✷',
                '도라는 달리기를 좋아하고 자신이 원하는 방향으로 나아가려 한다. 주변의 기대와 자신의 바람 사이에서 자신의 선택을 이어 가는 모습은 각자의 삶을 존중한다는 것이 무엇인지 생각하게 한다.',
                '사람마다 다른 감정과 삶의 방식을 인정하고 스스로 선택한 목표를 이어 가는 태도에 공감했다.',
                '내가 좋아하는 일을 계속하면서 다른 사람의 의견도 존중하려면 어떤 태도가 필요할까?',
                '『아몬드』에서 도라가 달리기를 대하는 태도에 주목해 보자. 『모순』의 김장우가 일상에서 자신이 소중히 여기는 것을 발견하는 방식과 비교해 읽어 보아도 좋다.'),
            'shim':character('심 박사','곁에서 온기를 건네는 조력자','배려, 존중, 책임','#82A58F','✳',
                '심 박사는 윤재의 주변에서 도움을 건네는 인물이다. 다른 사람을 자신의 기준으로만 판단하기보다 그가 놓인 상황에 관심을 기울이는 태도를 생각하게 한다. 돌봄에는 상대의 선택을 존중하는 일도 필요하다.',
                '상대의 마음을 완전히 알지 못해도 곁에 머물며 배려하는 선택에 공감했다.',
                '누군가를 도울 때 그 사람이 원하는 도움과 내가 주고 싶은 도움을 어떻게 구분할 수 있을까?',
                '『아몬드』에서 심 박사가 윤재를 대하는 모습을 살펴보자. 『파과』의 강 박사가 보여 주는 관심과 함께 읽으며 타인을 돌본다는 의미를 생각해 볼 수 있다.'),
        },
        'questions':[
            question('낯선 감정','윤재는 다른 사람들이 자연스럽게 느끼는 감정을 이해하는 데 어려움을 겪는다.','친구가 내가 쉽게 이해할 수 없는 이유로 속상해한다면?',[
                '어떤 상황에서 그런 감정이 생겼는지 차근차근 알아본다.','이유를 완전히 이해하지 못하더라도 친구의 곁에 있어 준다.','나도 비슷한 감정을 느꼈던 경험이 있는지 떠올린다.','서로 감정을 느끼는 방식이 다를 수 있다고 생각한다.'],['yunjae','shim','goni','dora'],('#43596D','#1B2D3C','#C9D9E8','almond')),
            question('타인의 시선','곤이는 다른 사람들이 자신을 바라보는 시선에 민감하게 반응하는 인물이다.','사람들이 나를 실제 모습과 다르게 평가한다면?',[
                '나를 제대로 이해해 주는 사람에게 내 마음을 이야기한다.','다른 사람의 평가보다 내가 원하는 삶에 집중한다.','상대가 나를 그렇게 판단한 이유를 살펴본다.','오해를 풀 수 있도록 상대와 차분히 이야기한다.'],['goni','dora','yunjae','shim'],('#643F47','#342731','#EDB5B5','mirror')),
            question('나만의 꿈','도라는 달리기를 좋아하며 자신이 원하는 방향으로 나아가려 한다.','내가 좋아하는 일을 주변 사람들이 이해하지 못한다면?',[
                '사람들의 의견도 듣되 나만의 목표를 유지한다.','나와 비슷한 관심사를 가진 사람을 찾아본다.','내가 그 일을 좋아하는 이유부터 생각해 본다.','주변 사람들과 조화를 이루며 꿈을 이어 갈 방법을 찾는다.'],['dora','goni','yunjae','shim'],('#695630','#342D20','#F5D88D','path')),
            question('가까워지는 과정','윤재와 곤이는 서로 매우 다른 사람이지만 조금씩 상대를 알아 간다.','나와 성격이 전혀 다른 사람과 가까워진다면?',[
                '상대가 편안해할 수 있도록 먼저 배려한다.','서로 다른 점을 관찰하며 상대를 이해해 본다.','함께 새로운 경험을 하며 자연스럽게 친해진다.','속마음을 나누며 진정한 관계를 만들고 싶다.'],['shim','yunjae','dora','goni'],('#3F5A4D','#21362F','#C5DFCA','bridge')),
            question('감정과 공감','','윤재가 다른 사람의 감정을 알아 가는 과정에서 가장 의미 있다고 생각하는 것은?',[
                '익숙하지 않은 감정도 이해하려 노력한다는 점','다른 사람을 통해 자신의 마음을 발견한다는 점','사람마다 감정을 표현하는 방식이 다르다는 점','타인을 이해하려는 작은 관심이 관계를 변화시킨다는 점'],['yunjae','goni','dora','shim'],('#4B4965','#28283B','#D5CBEF','ripples')),
            question('서로 다른 두 사람','','윤재와 곤이의 관계에서 가장 중요하다고 생각하는 것은?',[
                '자신의 마음을 보여 줄 수 있는 상대가 생겼다는 것','서로의 다름을 인정하고 관계를 이어 간다는 것','정반대의 사람이 서로에게 새로운 가능성을 보여 준다는 것','자신이 경험하지 못한 감정을 상대를 통해 알아 간다는 것'],['goni','shim','dora','yunjae'],('#5C465A','#302635','#E8C3D7','dialogue')),
            question('인간을 이해한다는 것','','『아몬드』가 던지는 질문에 대해 가장 공감하는 생각은?',[
                '사람은 각자의 방식으로 살아갈 수 있어야 한다.','타인을 이해하는 일은 지속적인 관심에서 시작된다.','감정과 행동의 이유를 알아 가는 과정이 중요하다.','누구에게나 자신의 진심을 알아주는 존재가 필요하다.'],['dora','shim','yunjae','goni'],('#415B5A','#223537','#D1E5D2','leaf')),
        ],
    },
    'contradiction': {
        'name':'모순','author':'양귀자','english':'CONTRADICTION',
        'theme':'마음과 현실이 서로 다른 방향을 가리킬 때, 나는 무엇을 선택할까?',
        'intro':'안진진은 어머니와 이모의 서로 다른 삶을 지켜보고, 다른 가치관을 가진 두 사람 사이에서 중요한 선택을 고민한다. 행복과 현실, 마음과 책임이 어떻게 얽혀 있는지 돌아보게 한다.',
        'palette':('#594D68','#292435','#DBCAE9','balance'),
        'characters':{
            'jinjin':character('안진진','삶의 의미를 고민하는 탐구자','성찰, 경험, 선택','#9483AA','◐',
                '안진진은 어머니와 이모의 서로 다른 삶을 보며 행복을 단순한 기준으로 설명하기 어렵다는 사실을 마주한다. 마음과 현실 사이에서 고민하면서 정답이 없는 선택의 의미를 탐색한다.',
                '겉으로 드러난 조건만으로 판단하지 않고 직접 경험하며 삶의 의미를 고민하는 선택에 공감했다.',
                '정답이 없는 선택 앞에서 내가 중요하게 여기는 기준은 무엇이며, 그 선택의 결과를 어떻게 받아들일까?',
                '『모순』에서 안진진이 어머니와 이모의 삶을 바라보는 시선과 자신의 선택을 함께 읽어 보자. 어떤 선택이 더 행복한지 단정하기보다 판단 기준이 어떻게 달라지는지 살펴보면 좋다.'),
            'mother':character('안진진의 어머니','현실을 살아 내는 실천가','생활력, 책임, 끈기','#AC805F','▣',
                '어머니는 순탄하지 않은 환경에서도 가족의 생활을 꾸려 나간다. 삶의 어려움에 대응하는 끈기는 중요한 힘이지만, 책임을 감당하는 사람 자신의 바람과 필요도 함께 생각하게 한다.',
                '당장 할 수 있는 일을 실천하고 일상과 소중한 관계에 책임을 지려는 태도에 공감했다.',
                '내가 맡은 책임을 다하면서도 자신의 필요를 돌보고 도움을 요청하려면 어떻게 할 수 있을까?',
                '『모순』에서 어머니가 어려운 일상을 이어 가는 모습과 이모의 생활을 비교해 보자. 삶의 조건과 행복이 항상 같은 방향을 가리키는지 생각해 볼 수 있다.'),
            'jangwoo':character('김장우','마음이 향하는 곳을 따르는 낭만가','감성, 자유, 진심','#819A72','❧',
                '김장우는 야생화 사진을 찍으며 일상 속 아름다움에 마음을 기울인다. 자신이 느끼는 의미를 소중히 여기는 태도는 삶의 즐거움을 보여 주지만, 현실적인 선택과 어떻게 조화를 이룰지도 생각하게 한다.',
                '외적인 조건보다 마음이 향하는 가치와 일상 속 즐거움을 중요하게 바라보았다.',
                '내 마음이 원하는 것을 존중하면서도 선택에 필요한 현실적인 조건을 어떻게 고려할 수 있을까?',
                '『모순』에서 김장우와 나영규가 삶을 대하는 방식을 비교해 보자. 『아몬드』의 도라가 자신이 좋아하는 일을 이어 가는 태도와 함께 읽어 보아도 좋다.'),
            'younggyu':character('나영규','미래를 설계하는 계획가','안정, 계획, 현실성','#536A85','▤',
                '나영규는 미래를 계획하고 안정적인 생활을 중요하게 여긴다. 계획을 통해 삶의 불확실성을 줄이려는 태도는 현실적인 힘이 되지만, 계획으로 설명하기 어려운 감정과 행복도 존재한다는 질문을 남긴다.',
                '장기적인 결과와 현실적인 조건을 살피고 더 나은 환경을 만들려는 선택에 공감했다.',
                '계획에 없던 변화가 생겼을 때 내가 지킬 기준과 유연하게 바꿀 기준은 무엇일까?',
                '『모순』에서 나영규의 계획적인 태도와 김장우의 가치관을 대비해 읽어 보자. 안진진이 두 삶의 방식 사이에서 무엇을 고민하는지도 눈여겨보면 좋다.'),
        },
        'questions':[
            question('마음과 현실 사이','안진진은 마음이 끌리는 선택과 현실적으로 안정적인 선택 사이에서 고민한다.','두 가지 선택 모두 장단점이 뚜렷하다면?',[
                '무엇을 선택하든 어떤 의미가 있을지 깊이 고민한다.','마음이 더 강하게 향하는 쪽을 선택한다.','장기적으로 안정적인 선택이 무엇인지 판단한다.','지금 내가 감당할 수 있는 선택부터 고려한다.'],['jinjin','jangwoo','younggyu','mother'],('#5B4D69','#2C2638','#DCCBEF','balance')),
            question('예상하지 못한 문제','안진진의 어머니는 순탄하지 않은 환경 속에서도 가족의 생활을 꾸려 나간다.','예상하지 못한 문제로 일상이 달라진다면?',[
                '당장 해결할 수 있는 일부터 시작한다.','상황을 분석하고 새로운 계획을 세운다.','그 일이 내 삶에 어떤 의미인지 생각해 본다.','달라진 환경에서도 나를 즐겁게 하는 것을 찾는다.'],['mother','younggyu','jinjin','jangwoo'],('#654938','#392B24','#EAC5A6','house')),
            question('평범한 하루','야생화 사진을 찍는 김장우는 일상 속 작은 아름다움에 마음을 기울인다.','아무 일정도 없는 하루가 생긴다면?',[
                '가 보고 싶었던 장소에 자유롭게 다녀온다.','밀린 일을 정리하고 일상의 여유를 되찾는다.','앞으로의 목표를 점검하고 시간을 계획한다.','혼자 시간을 보내며 최근의 삶을 돌아본다.'],['jangwoo','mother','younggyu','jinjin'],('#43583E','#28392A','#D2E4AF','garden')),
            question('미래의 모습','나영규는 미래를 계획하고 안정적인 생활을 추구한다.','10년 뒤의 내 모습을 상상한다면 무엇이 가장 중요할까?',[
                '경제적으로 안정되고 계획한 목표를 이루는 것','다양한 경험을 통해 나만의 답을 찾아가는 것','좋아하는 일을 하며 마음의 여유를 누리는 것','소중한 사람들과 일상을 든든하게 꾸려 가는 것'],['younggyu','jinjin','jangwoo','mother'],('#40546F','#263346','#BFD3EA','calendar')),
            question('서로 다른 행복','안진진의 어머니와 이모는 일란성 쌍둥이지만 매우 다른 삶을 살아간다.','두 사람의 삶을 비교했을 때 가장 인상 깊은 점은?',[
                '겉으로 보이는 조건만으로는 삶을 판단할 수 없다는 점','안정된 환경에서도 마음의 만족은 중요하다는 점','어려운 상황에서도 일상을 이어 가는 힘이 필요하다는 점','삶의 조건과 환경이 개인의 행복에 큰 영향을 줄 수 있다는 점'],['jinjin','jangwoo','mother','younggyu'],('#67544E','#352D2D','#E3CBBD','mirror')),
            question('선택의 의미','','안진진이 서로 다른 가치관을 지닌 두 사람 사이에서 고민하는 모습에서 가장 공감하는 부분은?',[
                '자신의 진심이 어디로 향하는지 알아가는 과정','선택한 이후의 생활까지 현실적으로 고려하는 과정','정답이 없는 문제를 스스로 고민하고 결정하는 과정','선택에 따르는 책임까지 생각해야 한다는 점'],['jangwoo','younggyu','jinjin','mother'],('#515366','#272D3D','#D8D2E7','path')),
            question('삶의 모순','','모든 조건이 완벽하더라도 반드시 행복한 것은 아니라는 생각에 대해 나는 어떻게 받아들이는가?',[
                '완벽하지 않아도 주어진 일상을 충실히 살아가는 것이 중요하다.','삶의 모순은 직접 경험하며 이해해 나가는 것이다.','마음이 느끼는 행복은 외적인 조건만으로 결정되지 않는다.','완벽한 삶은 없어도 더 나은 환경을 만들기 위해 노력할 수 있다.'],['mother','jinjin','jangwoo','younggyu'],('#5F4D60','#302738','#E4CDE9','balance')),
        ],
    },
    'fruit': {
        'name':'파과','author':'구병모','english':'PA-GWA',
        'theme':'시간이 흐르면서 나를 이루던 것들이 변한다면, 나는 무엇을 지키고 싶을까?',
        'intro':'조각은 자신을 오랫동안 지탱해 온 능력과 환경이 달라지는 것을 느낀다. 과거의 경험과 새로운 관계를 통해 변화, 상실, 존재의 가치에 대해 생각하게 하는 작품이다. 이 활동은 인물의 직업이나 폭력적 행동이 아닌 내면의 갈등과 삶을 대하는 태도에 주목한다.',
        'palette':('#504B5F','#252632','#D5CADF','hourglass'),
        'characters':{
            'jogak':character('조각','변화 속에서 의미를 발견하는 사람','적응, 독립, 애착','#80788E','◒',
                '조각은 자신을 지탱해 온 능력과 환경이 변하면서 이전의 삶을 돌아보게 된다. 독립적인 태도와 새롭게 생겨나는 애착 사이의 갈등은 잃어버리는 것뿐 아니라 앞으로 소중하게 여길 수 있는 것도 있음을 생각하게 한다.',
                '변화를 받아들이고 지금의 자신에게 맞는 방식과 새로운 삶의 의미를 찾는 선택에 공감했다.',
                '내가 익숙하게 해 오던 역할이 달라져도 여전히 소중하게 여길 수 있는 가치는 무엇일까?',
                '『파과』에서 조각이 강 박사와의 관계를 통해 일상을 새롭게 바라보는 과정에 주목해 보자. 『모순』의 안진진이 경험을 통해 자신의 삶을 돌아보는 모습과 비교할 수 있다.'),
            'ryu':character('류','자신만의 기준을 세우는 사람','원칙, 절제, 경험','#545B60','▥',
                '류는 조각의 과거와 삶의 기준에 영향을 준 인물이다. 그를 통해 오랫동안 쌓인 경험이 사람의 판단에 어떤 영향을 미치는지 살펴볼 수 있다. 다만 오래 지켜 온 기준이라고 해서 언제나 옳은 것은 아니며, 타인에 대한 존중과 함께 돌아볼 필요가 있다.',
                '경험에서 교훈을 얻고 변화 속에서도 스스로 납득할 수 있는 기준을 세우는 관점에 주목했다.',
                '내가 지키고 싶은 원칙이 나와 타인에게 도움이 되는지 어떤 기준으로 돌아볼 수 있을까?',
                '『파과』에서 조각이 과거의 경험을 바라보는 방식과 현재의 관계를 비교해 보자. 『모순』에서 나영규가 삶의 기준을 세우는 방식도 함께 생각할 수 있다.'),
            'tuwu':character('투우','지나간 일의 의미를 오래 생각하는 사람','인정 욕구, 경쟁심, 과거에 대한 집착','#A15F4E','◎',
                '투우는 과거의 경험이 현재의 감정과 타인을 바라보는 방식에 오래 영향을 미치는 인물이다. 인정받고 싶은 마음과 과거에 대한 집착은 그가 관계를 해석하는 방식에 갈등을 만든다. 이러한 감정에 공감하는 것과 타인에게 해를 끼치는 행동을 정당화하는 것은 다르다.',
                '지나간 경험의 의미, 자신의 노력을 인정받고 싶은 마음에 관련된 선택을 자주 했다. 이는 인물의 모든 행동에 동의한다는 뜻이 아니다.',
                '오래 마음에 남은 일에 의미를 부여하면서도 지금의 관계와 나 자신의 선택을 존중하려면 어떻게 할 수 있을까?',
                '『파과』에서 투우의 과거가 현재를 해석하는 방식에 어떤 영향을 미치는지 살펴보자. 『아몬드』의 곤이가 자신을 바라보는 타인의 시선에 반응하는 모습과 비교하며 감정과 행동을 구분해 생각해 볼 수 있다.'),
            'kang':character('강 박사','타인의 삶을 돌보는 사람','연민, 보호, 책임','#9CB5A2','✳',
                '강 박사는 조각에게 관심을 보이며 새로운 관계의 가능성을 드러내는 인물이다. 그의 모습은 상대를 한 사람으로 바라보고 돌보는 일이 지닌 의미를 생각하게 한다. 돌봄은 상대의 독립성과 선택을 존중할 때 더욱 의미가 있다.',
                '타인에게 관심을 기울이고 관계를 존중하며 필요한 도움을 주고받는 선택에 공감했다.',
                '다른 사람을 돌볼 때 상대의 선택을 존중하고 나의 책임 범위도 지키려면 어떻게 할까?',
                '『파과』에서 강 박사의 관심이 조각의 일상에 어떤 의미를 갖는지 읽어 보자. 『아몬드』의 심 박사가 윤재를 대하는 태도와 비교해 볼 수 있다.'),
        },
        'questions':[
            question('시간의 흐름','조각은 오랫동안 자신을 지탱해 온 능력과 환경이 변하고 있음을 느낀다.','예전에는 잘했던 일이 점점 어려워진다면?',[
                '지금의 나에게 맞는 새로운 방법을 찾아본다.','기본으로 돌아가 내가 지켜 온 기준을 점검한다.','예전의 성취를 떠올리며 지금의 변화가 아쉽게 느껴진다.','주변 사람의 도움을 받아 새로운 균형을 찾아본다.'],['jogak','ryu','tuwu','kang'],('#504A60','#282734','#D8CDE4','hourglass')),
            question('예상하지 못한 관계','조각은 강 박사를 만나면서 오랫동안 잊고 지냈던 감정과 마주한다.','예상하지 못했던 사람이 내게 특별한 존재가 된다면?',[
                '그 사람이 편안하고 행복하게 지내기를 바란다.','그 관계가 나를 어떻게 변화시키는지 살펴본다.','상대에게 내가 어떤 존재인지 궁금해진다.','서로 존중할 수 있는 적절한 관계를 만들어 간다.'],['kang','jogak','tuwu','ryu'],('#435D54','#23352F','#CCE0CD','bridge')),
            question('지나간 기억','과거의 경험은 『파과』 속 인물들이 현재를 살아가는 방식에 영향을 미친다.','오래전의 일이 여전히 내 마음에 남아 있다면?',[
                '그 경험에서 얻은 교훈을 현재의 기준으로 삼는다.','왜 그 일이 아직도 내게 중요한지 오래 생각한다.','믿을 만한 사람과 기억을 나누며 마음을 정리한다.','과거의 나와 지금의 내가 어떻게 달라졌는지 돌아본다.'],['ryu','tuwu','kang','jogak'],('#5C493F','#302925','#E6C9AE','ripples')),
            question('나의 가치','','오랫동안 맡아 왔던 역할에서 벗어나게 된다면 무엇을 가장 중요하게 생각할까?',[
                '내가 기울여 온 노력과 경험을 인정받는 것','역할이 달라져도 나만의 기준을 유지하는 것','새로운 일상에서 소중한 의미를 발견하는 것','주변 사람들과 관계를 이어 가는 것'],['tuwu','ryu','jogak','kang'],('#4F5862','#282E37','#D3DBE5','mirror')),
            question('변화하는 조각','','조각이 이전과 다른 삶의 의미를 발견하는 과정에서 가장 인상 깊은 것은?',[
                '사람은 시간이 지나도 새롭게 변할 수 있다는 점','오랫동안 형성된 기준이 쉽게 사라지지 않는다는 점','타인의 온기가 한 사람의 삶을 변화시킬 수 있다는 점','과거의 경험이 현재의 감정에도 영향을 미친다는 점'],['jogak','ryu','kang','tuwu'],('#5A4F69','#2E273B','#DCCDEE','leaf')),
            question('타인을 돌본다는 것','','강 박사가 조각에게 보여 주는 관심의 의미는 무엇이라고 생각하는가?',[
                '상대의 상황과 관계없이 한 사람으로 존중한다는 것','돌봄을 받는 경험이 새로운 삶의 가능성을 열어 준다는 것','누군가에게 인정받는 경험이 마음에 오래 남을 수 있다는 것','자신이 맡은 역할에 책임을 다하는 태도라는 것'],['kang','jogak','tuwu','ryu'],('#4C655A','#293B34','#D5E5D2','dialogue')),
            question('사라지는 것들의 가치','','시간이 지나면서 많은 것이 변하고 사라진다는 사실에 대해 가장 공감하는 생각은?',[
                '변하는 세상 속에서도 자신만의 원칙은 의미가 있다.','지나간 시간은 지금의 나를 이루는 중요한 일부이다.','모든 것이 영원하지 않기에 지금 곁에 있는 존재가 소중하다.','잃어버리는 것이 있어도 새로운 의미를 발견할 수 있다.'],['ryu','tuwu','kang','jogak'],('#5E5149','#302B2C','#E6D0BA','autumn')),
        ],
    },
}

# ── 2. 점수 계산: 선택지에 대응하는 인물 1점, 공동 1위는 모두 반환 ──
def score_answers(book_id, answers):
    book = BOOKS[book_id]
    if len(answers) != 7 or any(type(a) is not int or a not in range(4) for a in answers):
        raise ValueError('7개 질문에 모두 응답해야 합니다.')
    scores = dict.fromkeys(book['characters'], 0)
    for q, a in zip(book['questions'], answers):
        scores[q['options'][a][1]] += 1
    winners = [key for key, score in scores.items() if score == max(scores.values())]
    return scores, winners

# ── 3. 디자인: 직접 그린 기하학적 장면 SVG (외부 이미지 불필요) ──
ART = {
    'house': '<path d="M105 58 160 16 215 58Z" fill="currentColor"/><rect x="115" y="58" width="90" height="58" rx="2" fill="#EEE3C9"/><rect x="151" y="80" width="18" height="36" fill="#597B63"/><g fill="#597B63"><rect x="125" y="71" width="16" height="19"/><rect x="179" y="71" width="16" height="19"/></g><path d="M75 116V52m0 0-19 30h38Zm170 64V52m0 0-19 30h38Z" stroke="#92B99A" fill="#92B99A" stroke-width="2"/>',
    'leaf': '<path d="M160 117Q147 77 160 21" fill="none" stroke="currentColor" stroke-width="3"/><path d="M156 78Q91 77 107 30Q153 31 156 78M157 94Q217 94 224 47Q175 39 157 94M160 48Q142 16 176 8Q197 33 160 48" fill="currentColor" opacity=".8"/>',
    'garden': '<g stroke="#99B495" stroke-width="3" fill="none"><path d="M81 116V62m0 30-20-14m20 4 17-12M160 116V32m0 60-24-18m24 8 22-15M239 116V62m0 30-20-14m20 4 17-12"/></g><g fill="currentColor"><circle cx="81" cy="57" r="18"/><circle cx="160" cy="29" r="22"/><circle cx="239" cy="57" r="18"/></g><g fill="#fff" opacity=".4"><circle cx="81" cy="57" r="6"/><circle cx="160" cy="29" r="7"/><circle cx="239" cy="57" r="6"/></g>',
}
# 현대문학 장면에 맞춘 자체 제작 SVG
ART.update({
    'almond': '<path d="M160 9Q238 66 160 119Q82 66 160 9Z" fill="currentColor" opacity=".85"/><path d="M160 19Q128 66 160 109M160 19Q192 66 160 109" fill="none" stroke="#354658" stroke-width="2" opacity=".65"/>',
    'mirror': '<ellipse cx="160" cy="63" rx="41" ry="55" fill="none" stroke="currentColor" stroke-width="5"/><ellipse cx="160" cy="63" rx="34" ry="48" fill="currentColor" opacity=".18"/><path d="M143 25l-14 30m25-19-16 34" stroke="currentColor" stroke-width="3" stroke-linecap="round" opacity=".8"/>',
    'path': '<circle cx="202" cy="28" r="18" fill="currentColor" opacity=".85"/><path d="M0 102Q78 33 150 80Q232 33 320 99V130H0Z" fill="currentColor" opacity=".17"/><path d="M164 130Q99 105 156 83T203 48" stroke="currentColor" stroke-width="13" fill="none" stroke-linecap="round" opacity=".85"/>',
    'bridge': '<path d="M42 96Q160-31 278 96M42 96H278" fill="none" stroke="currentColor" stroke-width="4"/><path d="M78 96V62M119 96V34M160 96V23M201 96V34M242 96V62" stroke="currentColor" stroke-width="2" opacity=".55"/><path d="M24 113Q71 106 112 113T201 113T296 113" fill="none" stroke="currentColor" stroke-width="2" opacity=".45"/>',
    'ripples': '<g fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="160" cy="72" rx="98" ry="42" opacity=".3"/><ellipse cx="160" cy="72" rx="72" ry="30" opacity=".5"/><ellipse cx="160" cy="72" rx="43" ry="18" opacity=".7"/><ellipse cx="160" cy="72" rx="17" ry="7"/></g><circle cx="160" cy="42" r="5" fill="currentColor"/>',
    'dialogue': '<path d="M52 23H162Q175 23 175 36V65Q175 78 162 78H93L70 96V78H52Q40 78 40 65V36Q40 23 52 23Z" fill="currentColor" opacity=".9"/><path d="M177 57H268Q280 57 280 69V98Q280 110 268 110H252V125L232 110H177Q165 110 165 98V69Q165 57 177 57Z" fill="currentColor" opacity=".45"/><g fill="#28332F"><circle cx="80" cy="50" r="3"/><circle cx="108" cy="50" r="3"/><circle cx="136" cy="50" r="3"/></g>',
    'balance': '<path d="M160 15V112M118 113H202M76 43L244 36" stroke="currentColor" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="160" cy="40" r="7" fill="currentColor"/><path d="M76 43L49 87H103ZM244 36L217 80H271Z" stroke="currentColor" stroke-width="2" fill="none"/><path d="M49 87Q76 111 103 87M217 80Q244 104 271 80" fill="currentColor" opacity=".85"/>',
    'calendar': '<rect x="100" y="21" width="120" height="94" rx="9" fill="none" stroke="currentColor" stroke-width="3"/><path d="M100 46H220M126 13V32M194 13V32" stroke="currentColor" stroke-width="4" stroke-linecap="round"/><g fill="currentColor" opacity=".7"><rect x="116" y="58" width="17" height="13" rx="2"/><rect x="151" y="58" width="17" height="13" rx="2"/><rect x="186" y="58" width="17" height="13" rx="2"/><rect x="116" y="84" width="17" height="13" rx="2"/><rect x="151" y="84" width="17" height="13" rx="2"/><rect x="186" y="84" width="17" height="13" rx="2"/></g>',
    'hourglass': '<path d="M122 18H198M122 112H198M132 20Q130 48 160 65Q190 82 188 110M188 20Q190 48 160 65Q130 82 132 110" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/><path d="M140 39H180Q177 50 160 60Q143 50 140 39M137 106Q142 94 160 84Q178 94 183 106Z" fill="currentColor" opacity=".8"/><circle cx="160" cy="73" r="2" fill="currentColor"/>',
    'autumn': '<path d="M119 95Q110 31 205 18Q207 94 142 108Z" fill="currentColor" opacity=".8"/><path d="M110 121L194 30M146 84L143 54M166 62L185 68" stroke="#524037" stroke-width="2" fill="none"/><path d="M62 57Q78 65 80 82M228 78Q250 85 253 104" stroke="currentColor" stroke-width="3" fill="none" opacity=".5"/>',
})


CSS = '''
<style>
.stApp {background:#111923;color:#F8F2E9;}
[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:780px;padding-top:2.1rem;padding-bottom:2.5rem;}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label {color:#F8F2E9;}
[data-testid="stTabs"] button {color:#F8F2E9;font-size:1rem;white-space:nowrap;}
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {background:#E8C99A;}
.site-head{text-align:center;padding:.8rem 0 1.4rem;}
.site-head .eyebrow,.eyebrow{font-size:.72rem;letter-spacing:.19em;font-weight:650;color:#E8C99A;}
.site-head h1{font-size:clamp(1.8rem,6vw,2.6rem);margin:.3rem 0;}
.site-head p{font-size:.9rem;line-height:1.65;margin:.2rem 0;color:#D1D4D5;}
.scene{position:relative;overflow:hidden;text-align:center;border-radius:22px;padding:1.1rem 1rem 1.3rem;margin:.6rem 0 .85rem;border:1px solid #ffffff32;animation:appear .35s ease-out;}
.scene svg{display:block;width:min(100%,320px);height:120px;margin:0 auto .25rem;}
.scene h2{font-size:clamp(1.3rem,4.8vw,1.85rem);margin:.3rem 0;line-height:1.35;}
.scene p{max-width:550px;margin:.6rem auto 0;font-size:.95rem;line-height:1.8;word-break:keep-all;overflow-wrap:anywhere;}
.scene .eyebrow{color:inherit;}
.question-title{font-size:1.23rem;font-weight:700;line-height:1.6;margin:1rem 0 .25rem;word-break:keep-all;overflow-wrap:anywhere;}
[data-testid="stRadio"] [role="radiogroup"]{gap:.55rem;}
[data-testid="stRadio"] label[data-baseweb="radio"]{border:1px solid #FFFFFF30;background:#FFFFFF08;border-radius:13px;padding:.8rem .75rem;align-items:center;}
[data-testid="stRadio"] label[data-baseweb="radio"] p{line-height:1.55;word-break:keep-all;overflow-wrap:anywhere;}
.stButton button{border-radius:12px;min-height:2.8rem;font-weight:650;}
.stButton button[kind="primary"] p{color:#17202C;}
.stButton button[kind="primary"]:disabled p{color:#A1A8AF;}
[data-testid="stExpander"]{border-radius:12px;background:#ffffff06;}
.result-card{border:1px solid #ffffff40;background:#192431;border-radius:20px;padding:1.3rem;margin:.8rem 0;animation:appear .35s ease-out;}
.result-card h2,.result-card .type,.result-card .values{text-align:center;}
.result-card h2{margin:.15rem 0;font-size:1.75rem;}
.result-card .symbol{font-size:3.3rem;line-height:1.1;text-align:center;}
.result-card .type{font-weight:650;margin:.3rem 0;}
.result-card .values{color:#E8C99A;margin:.4rem 0 1.2rem;font-size:.88rem;}
.result-card p{line-height:1.75;word-break:keep-all;overflow-wrap:anywhere;}
.result-card .section-label{font-size:.75rem;font-weight:700;letter-spacing:.08em;color:#E8C99A;margin:1.05rem 0 .2rem;}
.swatch{display:inline-block;width:20px;height:20px;border-radius:50%;border:1px solid #ffffff80;vertical-align:middle;margin-right:.5rem;}
.reflect{border-top:1px solid #ffffff24;margin-top:1rem;padding-top:.25rem;}
@keyframes appear{from{opacity:.35;transform:translateY(5px)}to{opacity:1;transform:translateY(0)}}
@media(prefers-reduced-motion:reduce){.scene,.result-card{animation:none;}}
@media(max-width:600px){.block-container{padding:1.2rem .85rem 2rem}.site-head{padding:.5rem 0 1rem}.scene{padding:1rem .7rem}.scene svg{height:100px}.result-card{padding:1rem}[data-testid="stTabs"] button{font-size:.9rem;}}
</style>
'''


def scene_card(palette, eyebrow, title, text):
    upper, lower, accent, art = palette
    return (f'<div class="scene" style="color:{accent};background:radial-gradient(ellipse at 50% 0%,{accent}20,transparent 75%),linear-gradient(145deg,{upper},{lower});border-color:{accent}66">'
            f'<div class="eyebrow">{escape(eyebrow)}</div>'
            f'<svg viewBox="0 0 320 130" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
            '<g fill="currentColor" opacity=".5"><circle cx="35" cy="20" r="2"/><circle cx="275" cy="27" r="2"/><circle cx="54" cy="82" r="1.5"/><circle cx="263" cy="95" r="1.5"/></g>'
            f'{ART[art]}</svg><h2>{escape(title)}</h2>'
            + (f'<p>{escape(text)}</p>' if text else '') + '</div>')


def result_card(c, value, evidence):
    evidence_html = ''.join(f'<p>· {escape(e)}</p>' for e in evidence)
    return (f'<div class="result-card" style="border-color:{c["color"]}">'
            f'<div class="symbol" style="color:{c["color"]}">{escape(c["symbol"])}</div>'
            f'<h2>{escape(c["name"])}</h2><p class="type">{escape(c["title"])}</p>'
            f'<p class="values">{escape(c["values"])} · {value}/7점</p>'
            f'<p class="section-label">작품 속 인물 — 가치와 갈등</p><p>{escape(c["story"])}</p>'
            f'<p class="section-label">나의 응답과 연결되는 이유</p><p>{escape(c["match"])}</p>{evidence_html}'
            f'<p class="section-label">인물의 상징 색상</p><p><span class="swatch" style="background:{c["color"]}"></span>{c["color"]}</p>'
            f'<div class="reflect"><p class="section-label">작품에서 나의 삶으로</p><p>{escape(c["reflect"])}</p>'
            f'<p class="section-label">이런 시선으로 작품을 읽어 보세요</p><p>{escape(c["recommend"])}</p></div></div>')

# ── 4. 상태와 화면: 작품별 진행 상황/응답 분리 ──
def state_key(book_id, item):
    return f'modern_{book_id}_{item}'


def initialize(book_id):
    if state_key(book_id,'page') not in st.session_state:
        st.session_state[state_key(book_id,'page')] = -1
        st.session_state[state_key(book_id,'answers')] = [None]*7


def reset(book_id):
    st.session_state[state_key(book_id,'page')] = -1
    st.session_state[state_key(book_id,'answers')] = [None]*7
    for i in range(7):
        st.session_state.pop(state_key(book_id,f'choice_{i}'),None)


def go(book_id, page):
    st.session_state[state_key(book_id,'page')] = page


def save_choice(book_id, i):
    answers = list(st.session_state[state_key(book_id,'answers')])
    answers[i] = st.session_state[state_key(book_id,f'choice_{i}')]
    st.session_state[state_key(book_id,'answers')] = answers


def render_book(book_id):
    initialize(book_id)
    book = BOOKS[book_id]
    page = st.session_state[state_key(book_id,'page')]
    answers = st.session_state[state_key(book_id,'answers')]
    palette = book['questions'][page]['palette'] if 0 <= page < 7 else book['palette']
    accent = palette[2]
    # st.tabs는 모든 탭을 실행하므로 스타일은 작품별 컨테이너로 제한한다.
    scope = f'.st-key-book_{book_id}'
    scoped_css = (f'<style>{scope}{{background:linear-gradient(155deg,{palette[0]}28,{palette[1]}10);border-radius:20px;padding:.75rem;}}'
                  f'{scope} [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)'
                  f'{{border-color:{accent};background:{accent}22;}}'
                  f'{scope} .stButton button[kind="primary"]:not(:disabled){{background:{accent};border-color:{accent};color:#17202C;}}'
                  f'{scope} [data-testid="stProgress"] [role="progressbar"] > div{{background:{accent};}}</style>')
    with st.container(key=f'book_{book_id}'):
        st.markdown(scoped_css, unsafe_allow_html=True)
        if page == -1:
            st.markdown(scene_card(palette, book['english'], book['name'], book['theme']), unsafe_allow_html=True)
            st.caption(book['author'] + ' · 현대문학')
            st.write(book['intro'])
            with st.expander('등장인물 알아보기 (내용 일부 포함)'):
                for c in book['characters'].values():
                    st.markdown(f"**{c['symbol']} {c['name']}**")
                    st.write(c['story'])
            st.caption('상황 선택형 4문항 · 인물 해석형 3문항 · 정답은 없습니다.')
            st.button('작품 속으로 →', key=state_key(book_id,'start'), on_click=go, args=(book_id,0), type='primary', use_container_width=True)
            return
        if 0 <= page < 7:
            q = book['questions'][page]
            kind = '상황 선택형' if page < 4 else '인물 해석형'
            st.caption(f'CHAPTER {page+1:02d} / 07 · {kind} · 응답 {sum(a is not None for a in answers)}/7')
            st.progress(sum(a is not None for a in answers)/7)
            st.markdown(scene_card(palette,book['english'],q['title'],q['scene']), unsafe_allow_html=True)
            st.markdown(f'<div class="question-title">Q{page+1}. {escape(q["prompt"])}</div>', unsafe_allow_html=True)
            choice_key = state_key(book_id,f'choice_{page}')
            # 화면에서 사라진 위젯은 Streamlit이 제거할 수 있으므로 별도 응답 목록을 유지한다.
            if choice_key not in st.session_state:
                st.session_state[choice_key] = answers[page]
            choice = st.radio('나의 선택',range(4),index=None,
                              format_func=lambda i: f'{"ABCD"[i]}. {q["options"][i][0]}',
                              key=choice_key, on_change=save_choice,args=(book_id,page),label_visibility='collapsed')
            prev,next_col = st.columns([1,2])
            prev.button('← 이전',key=state_key(book_id,'prev'),on_click=go,args=(book_id,page-1),use_container_width=True)
            next_col.button('결과 확인하기 ✦' if page==6 else '다음 질문 →',key=state_key(book_id,'next'),
                            disabled=choice is None,on_click=go,args=(book_id,page+1),type='primary',use_container_width=True)
            return
        if any(a is None for a in answers):
            st.warning('아직 응답하지 않은 질문이 있습니다.')
            st.button('미응답 질문으로 이동',key=state_key(book_id,'missing'),on_click=go,args=(book_id,answers.index(None)))
            return
        scores,winners = score_answers(book_id,answers)
        st.progress(1.0)
        st.caption('YOUR LITERARY CHARACTER · 마지막 장')
        st.subheader('나와 닮은 문학 속 인물')
        st.write('일곱 번의 선택에서 가장 자주 나타난 문학적 관점을 만나 보세요. 공감한 선택과 인물의 모든 행동은 구분해서 생각해 보세요.')
        if len(winners)>1:
            st.info('공동 1위입니다. 여러 인물의 가치관에 공감한 결과이므로 모두 함께 보여 드립니다.')
        for k in winners:
            evidence = [f'Q{i+1} {q["title"]} — {q["options"][a][0]}' for i,(q,a) in enumerate(zip(book['questions'],answers)) if q['options'][a][1]==k]
            # 실제 선택 근거 중 앞의 두 개를 카드에 표시한다.
            st.markdown(result_card(book['characters'][k],scores[k],evidence[:2]),unsafe_allow_html=True)
        with st.expander('인물별 응답 점수 및 선택 근거 보기'):
            for k,value in sorted(scores.items(),key=lambda kv:-kv[1]):
                st.write(f"{book['characters'][k]['name']} · {value}/7점")
                st.progress(value/7)
            for i,(q,a) in enumerate(zip(book['questions'],answers)):
                st.markdown(f"**Q{i+1}. {q['title']}** · {book['characters'][q['options'][a][1]]['name']}")
                st.write(q['options'][a][0])
        st.caption('이 결과는 이번 응답을 인물에 대한 문학적 해석과 연결한 것이며, 실제 성격이나 심리 상태를 진단하지 않습니다. 다른 인물의 시선도 함께 탐구해 보세요.')
        st.button('← 마지막 질문으로 돌아가기',key=state_key(book_id,'back_result'),on_click=go,args=(book_id,6),use_container_width=True)
        st.button('처음부터 다시 하기',key=state_key(book_id,'reset'),on_click=reset,args=(book_id,),use_container_width=True)


def main():
    st.set_page_config(page_title='문학 속 또 다른 나 | 현대문학',page_icon='✦',layout='centered',initial_sidebar_state='collapsed')
    st.markdown(CSS,unsafe_allow_html=True)
    st.markdown('<div class="site-head"><div class="eyebrow">LITERATURE &amp; ME · MODERN</div><h1>문학 속 또 다른 나</h1><p>작품 속 인물의 선택을 이해하고, 나와 닮은 시선을 발견하는 시간.</p></div>',unsafe_allow_html=True)
    ids=list(BOOKS)
    tabs=st.tabs([BOOKS[k]['name'] for k in ids])
    for k,tab in zip(ids,tabs):
        with tab:
            render_book(k)
    st.divider()
    st.caption('문학동아리 체험 활동 · 응답은 현재 접속 세션에서만 사용하며 이 앱은 별도로 수집하거나 저장하지 않습니다. 문항과 결과는 활동을 위한 문학적 해석입니다.')


if __name__ == '__main__':
    main()
