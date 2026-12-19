
import streamlit as st
import pandas as pd
import re

st.set_page_config(
    page_title="COSMETIC LAB",
    page_icon="🌿",
    layout="wide"
)

# =====================================
# 성분 데이터베이스
# =====================================

ING = {
    "글리세린": ("보습", "수분 유지에 사용되는 보습제"),
    "히알루론산": ("보습", "물과 결합하는 고분자 보습 성분"),
    "세라마이드": ("피부 장벽 보호", "피부 장벽의 지질과 관련된 성분군"),
    "판테놀": ("진정", "보습 및 피부 컨디셔닝에 사용"),
    "나이아신아마이드": ("미백", "비타민 B3 유도체"),
    "병풀추출물": ("진정", "피부 컨디셔닝에 사용되는 식물 추출물"),
    "마데카소사이드": ("진정", "병풀 유래 성분"),
    "알란토인": ("진정", "피부 보호 및 컨디셔닝"),
    "살리실산": ("각질 관리", "각질 관리에 사용"),
    "스쿠알란": ("보습", "피부를 부드럽게 하는 유연제"),
    "베타인": ("보습", "수분 유지에 사용"),
    "향료": ("향 부여", "제품에 향을 부여"),
    "에탄올": ("용매", "다른 성분을 녹이는 용매"),
    "토코페롤": ("항산화", "항산화에 사용되는 비타민 E"),
    "디메티콘": ("피부 보호", "피부 컨디셔닝에 사용되는 실리콘"),
    "폴리에틸렌": ("제형 조절", "제품의 질감 조절"),
    "옥시벤존": ("자외선 차단", "자외선을 흡수하는 성분"),
    "옥티녹세이트": ("자외선 차단", "자외선을 흡수하는 성분"),
    "세라마이드엔피": ("피부 장벽 보호", "세라마이드의 한 종류"),
    "콜레스테롤": ("피부 장벽 보호", "피부 장벽의 지질 관련 성분"),
    "소듐하이알루로네이트": ("보습", "히알루론산의 나트륨염"),
    "베타-글루칸": ("보습", "피부 컨디셔닝에 쓰이는 다당류"),
    "정제수": ("용매", "화장품의 기본 용매"),
    "부틸렌글라이콜": ("보습", "보습제 및 용매"),
    "프로판다이올": ("보습", "보습제 및 용매"),
    "징크옥사이드": ("자외선 차단", "무기 자외선 차단 성분"),
    "티타늄디옥사이드": ("자외선 차단", "무기 차단 성분 또는 색소"),
    "세테아릴알코올": ("제형 조절", "지방알코올로 제형 안정에 사용"),
    "페녹시에탄올": ("보존", "제품 보존에 사용"),
    "페트롤라툼": ("보습", "수분 증발 감소에 사용"),
    "카프릴릭/카프릭트라이글리세라이드": (
        "피부 보호", "피부를 부드럽게 하는 유연제"
    )
}

FUNCTIONS = [
    "보습", "진정", "피부 장벽 보호",
    "각질 관리", "미백", "항산화",
    "자외선 차단", "세정",
    "피부 보호", "피부 관리"
]

ALIASES = {
    "다이메티콘": "디메티콘",
    "dimethicone": "디메티콘",
    "glycerin": "글리세린",
    "panthenol": "판테놀",
    "niacinamide": "나이아신아마이드",
    "fragrance": "향료",
    "parfum": "향료",
    "ethanol": "에탄올",
    "salicylic acid": "살리실산",
    "ceramide np": "세라마이드엔피",
    "sodium hyaluronate": "소듐하이알루로네이트",
    "water": "정제수",
    "aqua": "정제수"
}

# =====================================
# 환경 정보
# =====================================

ENV = {
    "글리세린": (
        "생분해성 검토", "생분해 관련 자료 확인"
    ),
    "히알루론산": (
        "생분해성 검토", "고분자의 생물학적 분해 조건 확인"
    ),
    "에탄올": (
        "생분해성 검토", "배출량 및 생분해 조건 고려"
    ),
    "베타인": (
        "생분해성 검토", "생분해 관련 자료 확인"
    ),
    "스쿠알란": (
        "원료 공급망", "원료 유래 및 생산 공정 확인"
    ),
    "병풀추출물": (
        "원료 공급망", "재배 및 추출 과정의 환경 영향 확인"
    ),
    "향료": (
        "추가 확인 필요", "혼합물의 개별 환경 정보 필요"
    ),
    "살리실산": (
        "수생 환경 검토", "노출 조건 및 배출 농도 확인"
    ),
    "디메티콘": (
        "환경 잔류 검토", "고분자의 환경 거동 확인"
    ),
    "폴리에틸렌": (
        "환경 잔류 검토", "고체 미세플라스틱 형태인지 확인"
    ),
    "옥시벤존": (
        "수생 환경 검토", "수생 생태계 관련 자료 확인"
    ),
    "옥티녹세이트": (
        "수생 환경 검토", "수생 생태계 관련 자료 확인"
    )
}

ECO = [
    "생분해성 성분 정보",
    "수생 환경 검토 성분 제외",
    "폴리에틸렌 제외",
    "재활용 가능한 포장",
    "동물복지 관련 인증"
]

BUDGETS = [
    "제한 없음",
    "1만 원 미만",
    "1만~2만 원 미만",
    "2만~3만 원 미만",
    "3만 원 이상"
]

def norm(s):
    s = s.strip().casefold()
    return ALIASES.get(s, s)


def parse(s):
    return list(dict.fromkeys(
        norm(x)
        for x in re.split(r"[,;\n，]+", s)
        if x.strip()
    ))


def make(kind, funcs, items=None, price=None,
         eco=None, brand="", url="", real=False):

    return {
        "type": kind,
        "functions": funcs,
        "ingredients": items or [],
        "price": price,
        "eco": eco or [],
        "brand": brand,
        "url": url,
        "real": real
    }

# =====================================
# 가상 제품 데이터
# =====================================

demo = {
    "히알루론 수분 크림": make(
        "크림", ["보습", "피부 장벽 보호"],
        parse("히알루론산,글리세린,세라마이드,스쿠알란"),
        18000, ["재활용 가능한 포장"]
    ),

    "시카 진정 세럼": make(
        "세럼", ["진정", "보습"],
        parse("병풀추출물,마데카소사이드,판테놀,알란토인"),
        22000, ["재활용 가능한 포장"]
    ),

    "브라이트닝 앰플": make(
        "앰플", ["미백", "보습", "항산화"],
        parse("나이아신아마이드,글리세린,토코페롤"),
        28000
    ),

    "약산성 보습 토너": make(
        "토너", ["보습", "진정"],
        parse("베타인,글리세린,판테놀"),
        9500, ["재활용 가능한 포장"]
    ),

    "각질 케어 토너": make(
        "토너", ["각질 관리"],
        parse("살리실산,글리세린,에탄올"),
        15000
    ),

    "세라마이드 장벽 크림": make(
        "크림", ["피부 장벽 보호", "보습", "진정"],
        parse("세라마이드,판테놀,스쿠알란,글리세린"),
        32000, ["재활용 가능한 포장"]
    ),

    "데일리 모이스처 로션": make(
        "로션", ["보습", "항산화"],
        parse("글리세린,베타인,향료,토코페롤,디메티콘"),
        12000
    ),

    "수분 진정 앰플": make(
        "앰플", ["보습", "진정"],
        parse("히알루론산,병풀추출물,알란토인"),
        19000, ["재활용 가능한 포장"]
    ),

    "데일리 선크림": make(
        "선크림", ["자외선 차단", "보습"],
        parse("옥시벤존,옥티녹세이트,글리세린,디메티콘"),
        25000
    ),

    "스크럽 클렌저": make(
        "클렌저", ["세정", "각질 관리"],
        parse("폴리에틸렌,글리세린,향료"),
        8000
    )
}

# =====================================
# 실제 제품 후보 150개
# =====================================

CATALOG = """에스트라|아토베리어365 크림|크림|보습,피부 장벽 보호
에스트라|아토베리어365 캡슐 토너|토너|보습,피부 장벽 보호
에스트라|아토베리어365 하이드로 수딩크림|크림|보습
에스트라|아토베리어365 로션|로션|보습,피부 장벽 보호
에스트라|아토베리어365 세라-히알 속수분 앰플|앰플|보습,피부 장벽 보호
라운드랩|1025 독도 토너|토너|보습
라운드랩|자작나무 수분 선크림|선크림|보습,자외선 차단
토리든|다이브인 저분자 히알루론산 세럼|세럼|보습
토리든|다이브인 수딩 크림|크림|보습,진정
아누아|어성초 77 수분 진정 토너|토너|보습,진정
아누아|어성초 80 수분 진정 앰플|앰플|보습,진정
일리윤|세라마이드 아토 집중크림|크림|보습,피부 장벽 보호
일리윤|세라마이드 아토 젠틀 스킨 클렌저|클렌저|세정,보습
메디힐|티트리 트러블 패드|패드|진정
라로슈포제|시카플라스트 밤 B5+|크림|보습,진정,피부 장벽 보호
세타필|젠틀 스킨 클렌저|클렌저|세정,보습
세타필|모이스춰라이징 로션|로션|보습
닥터지|레드 블레미쉬 클리어 수딩 크림|크림|보습,진정
닥터지|그린 마일드 업 선 플러스|선크림|자외선 차단
아이소이|블레미쉬 케어 업 세럼|세럼|보습
메디큐브|제로 모공 패드 2.0|패드|각질 관리
피지오겔|데일리 모이스쳐 테라피 페이셜 크림|크림|보습,피부 장벽 보호
비플레인|녹두 약산성 클렌징폼|클렌저|세정
라네즈|크림 스킨|토너|보습
이니스프리|그린티 씨드 히알루론산 세럼|세럼|보습
라운드랩|1025 독도 클렌저|클렌저|세정
라운드랩|1025 독도 로션|로션|보습
라운드랩|1025 독도 크림|크림|보습
라운드랩|자작나무 수분 크림|크림|보습
라운드랩|자작나무 수분 토너|토너|보습
토리든|다이브인 토너|토너|보습
토리든|다이브인 클렌징폼|클렌저|세정
토리든|솔리드인 세라마이드 크림|크림|보습,피부 장벽 보호
토리든|밸런스풀 시카 세럼|세럼|진정
토리든|밸런스풀 시카 크림|크림|진정,보습
아누아|어성초 포어 컨트롤 클렌징 오일|클렌징 오일|세정
아누아|어성초 77 클리어 패드|패드|각질 관리
아누아|어성초 70 데일리 릴리프 로션|로션|보습
아누아|복숭아 70 나이아신 세럼|세럼|보습
메디큐브|제로 모공 원데이 세럼|세럼|각질 관리
메디큐브|콜라겐 젤리 크림|크림|보습
메디큐브|제로 폼 클렌저|클렌저|세정
메디힐|마데카소사이드 흔적 패드|패드|진정
메디힐|워터마이드 속보습 패드|패드|보습
메디힐|콜라겐 채움 패드|패드|보습
닥터지|레드 블레미쉬 클리어 수딩 토너|토너|진정,보습
닥터지|약산성 클렌징 젤 폼|클렌저|세정
닥터지|더모이스처 배리어 D 인텐스 크림|크림|보습,피부 장벽 보호
이니스프리|그린티 씨드 히알루론산 크림|크림|보습
이니스프리|그린티 아미노 수분 클렌징폼|클렌저|세정
이니스프리|레티놀 시카 리페어 앰플|앰플|피부 관리
라네즈|워터뱅크 블루 히알루로닉 세럼|세럼|보습
라네즈|워터뱅크 블루 히알루로닉 크림|크림|보습
라네즈|워터 슬리핑 마스크|마스크팩|보습
코스알엑스|어드밴스드 스네일 96 뮤신 파워 에센스|에센스|보습
코스알엑스|어드밴스드 스네일 92 올인원 크림|크림|보습
코스알엑스|약산성 굿모닝 젤 클렌저|클렌저|세정
코스알엑스|하이드리움 트리플 히알루로닉 모이스처 앰플|앰플|보습
스킨1004|마다가스카르 센텔라 앰플|앰플|진정
스킨1004|마다가스카르 센텔라 토닝 토너|토너|각질 관리
스킨1004|히알루시카 워터핏 선 세럼|선크림|보습,자외선 차단
조선미녀|맑은쌀 선크림|선크림|자외선 차단
조선미녀|인삼 에센스 워터|에센스|보습
조선미녀|광채 세럼|세럼|보습
믹순|콩 에센스|에센스|보습,각질 관리
믹순|병풀 에센스|에센스|진정
아비브|어성초 스팟 패드 카밍 터치|패드|진정
아비브|어성초 에센스 카밍 펌프|에센스|진정
넘버즈인|1번 순한 진정 맑은 물막 선크림|선크림|자외선 차단
넘버즈인|3번 결광가득 에센스 토너|토너|보습
바이오더마|센시비오 H2O|클렌징 워터|세정
바이오더마|아토덤 크림 울트라|크림|보습
바이오더마|아토덤 인텐시브 밤|크림|보습,피부 장벽 보호
아벤느|오 떼르말|미스트|피부 관리
아벤느|시칼파트 플러스 크림|크림|피부 보호
아벤느|톨레랑스 컨트롤 크림|크림|보습
유세린|아쿠아포린 액티브 크림|크림|보습
유세린|하이알루론 필러 세럼|세럼|보습
세라비|모이스처라이징 크림|크림|보습,피부 장벽 보호
세라비|하이드레이팅 클렌저|클렌저|세정
세라비|포밍 클렌저|클렌저|세정
키엘|울트라 훼이셜 크림|크림|보습
키엘|칼렌듈라 허벌 엑스트랙트 토너|토너|피부 관리
더오디너리|히알루로닉 애시드 2% + B5|세럼|보습
더오디너리|스쿠알란 클렌저|클렌저|세정
하다라보|고쿠쥰 로션|토너|보습
하다라보|고쿠쥰 밀크|로션|보습
마녀공장|퓨어 클렌징 오일|클렌징 오일|세정
마녀공장|비피다 바이옴 콤플렉스 앰플|앰플|보습
바닐라코|클린 잇 제로 클렌징 밤 오리지널|클렌징 밤|세정
바닐라코|클린 잇 제로 클렌징 밤 퓨리파잉|클렌징 밤|세정
구달|청귤 비타C 잡티 케어 세럼|세럼|피부 관리
구달|청귤 비타C 토너 패드|패드|피부 관리
셀퓨전씨|레이저 썬스크린 100|선크림|자외선 차단
셀퓨전씨|어드밴스드 클리어 썬스크린 100|선크림|자외선 차단
아이소이|모이스춰 닥터 크림|크림|보습
비플레인|시카테롤 앰플|앰플|진정
라로슈포제|똘러리앙 더모 클렌저|클렌저|세정
세타필|모이스춰라이징 크림|크림|보습
일리윤|세라마이드 아토 로션|로션|보습,피부 장벽 보호
에뛰드|순정 약산성 5.5 진정 토너|토너|진정,보습
에뛰드|순정 2x 장벽강화 크림|크림|보습,피부 장벽 보호
에뛰드|순정 약산성 6.5 휩 클렌저|클렌저|세정
아비브|부활초 크림 뉴트리션 튜브|크림|보습
아비브|약산성 pH 시트 마스크 어성초 핏|마스크팩|진정
아비브|수분초 히알루론 크림|크림|보습
달바|화이트 트러플 퍼스트 스프레이 세럼|미스트|보습
달바|워터풀 에센스 선크림|선크림|자외선 차단,보습
달바|화이트 트러플 더블 세럼 앤 크림|크림|보습
웰라쥬|리얼 히알루로닉 블루 100 앰플|앰플|보습
웰라쥬|리얼 히알루로닉 크림|크림|보습
스킨푸드|캐롯 카로틴 카밍 워터 패드|패드|진정,보습
스킨푸드|로열허니 프로폴리스 인리치 에센스|에센스|보습
스킨푸드|블랙슈가 퍼펙트 에센셜 스크럽|스크럽|각질 관리
한율|어린쑥 수분진정 크림|크림|진정,보습
한율|어린쑥 수분진정 토너|토너|진정,보습
한율|어린쑥 진정 맑은 클렌징폼|클렌저|세정
프리메라|오가니언스 워터|토너|보습
프리메라|알파인 베리 워터리 크림|크림|보습
프리메라|페이셜 마일드 필링|필링젤|각질 관리
아이오페|바이오 컨디셔닝 에센스|에센스|보습
아이오페|스템3 앰플|앰플|보습
설화수|윤조에센스|에센스|보습
설화수|순행클렌징폼|클렌저|세정
설화수|순행클렌징오일|클렌징 오일|세정
헤라|UV 프로텍터 멀티디펜스|선크림|자외선 차단
헤라|하이드로 리플렉팅 토너|토너|보습
닥터자르트|세라마이딘 크림|크림|보습,피부 장벽 보호
닥터자르트|시카페어 크림|크림|진정,보습
닥터자르트|세라마이딘 립페어|립밤|보습
유리아쥬|스틱레브르 오리지널|립밤|보습
유리아쥬|제모스 세라뜨|크림|보습
유리아쥬|오 떼르말|미스트|피부 관리
바세린|오리지널 프로텍팅 젤리|멀티밤|보습,피부 보호
바세린|립 테라피 오리지널|립밤|보습
뉴트로지나|하이드로 부스트 워터 젤|크림|보습
뉴트로지나|딥클린 포밍 클렌저|클렌저|세정
뉴트로지나|노르웨이젼 포뮬러 핸드크림|핸드크림|보습
니베아|크림|크림|보습
니베아|소프트 크림|크림|보습
니베아|립케어 오리지널|립밤|보습
클리니크|모이스춰 써지 100H|크림|보습
클리니크|드라마티컬리 디퍼런트 모이스춰라이징 로션+|로션|보습
클리니크|테이크 더 데이 오프 클렌징 밤|클렌징 밤|세정
록시땅|시어 버터 핸드크림|핸드크림|보습
록시땅|아몬드 샤워 오일|바디워시|세정
아비노|데일리 모이스춰라이징 로션|바디로션|보습
아비노|스킨 릴리프 모이스춰라이징 로션|바디로션|보습
라운드랩|소나무 진정 시카 앰플|앰플|진정
라운드랩|약콩 영양 크림|크림|보습"""

# =====================================
# 브랜드 홈페이지
# =====================================

URLS = {
    "에스트라": "https://www.aestura.com/",
    "라운드랩": "https://roundlab.co.kr/",
    "토리든": "https://torriden.com/",
    "아누아": "https://anua.kr/",
    "일리윤": "https://www.illiyoon.com/",
    "메디힐": "https://medihealshop.com/",
    "라로슈포제": "https://www.laroche-posay.com/",
    "세타필": "https://www.cetaphil.com/",
    "닥터지": "https://www.dr-g.co.kr/",
    "아이소이": "https://www.isoi.co.kr/",
    "메디큐브": "https://themedicube.co.kr/",
    "비플레인": "https://beplain.co.kr/",
    "라네즈": "https://www.laneige.com/kr/ko/",
    "이니스프리": "https://www.innisfree.com/",
    "코스알엑스": "https://www.cosrx.com/",
    "스킨1004": "https://skin1004.com/",
    "조선미녀": "https://beautyofjoseon.com/",
    "믹순": "https://mixsoon.co.kr/",
    "아비브": "https://abib.com/",
    "넘버즈인": "https://numbuzin.com/",
    "바이오더마": "https://www.bioderma.com/",
    "아벤느": "https://www.eau-thermale-avene.com/",
    "유세린": "https://www.eucerin.com/",
    "세라비": "https://www.cerave.com/",
    "키엘": "https://www.kiehls.com/",
    "더오디너리": "https://theordinary.com/",
    "하다라보": "https://www.hadalabo.jp/",
    "마녀공장": "https://manyo.co.kr/",
    "바닐라코": "https://banilaco.com/",
    "구달": "https://www.clubclio.co.kr/",
    "셀퓨전씨": "https://cellfusionc.co.kr/"
}

real = {}

for line in CATALOG.splitlines():

    brand, name, kind, funcs = line.split("|")

    real[brand + " " + name] = make(
        kind,
        funcs.split(","),
        brand=brand,
        url=URLS.get(brand, ""),
        real=True
    )

# 일부 주요 성분 참고 데이터
# 전성분이 아니며 공식 라벨 재확인 필요

PARTIAL = {
    "에스트라 아토베리어365 크림":
        "글리세린,스쿠알란,베타인,알란토인,나이아신아마이드,세라마이드엔피,디메티콘",

    "에스트라 아토베리어365 캡슐 토너":
        "글리세린,세라마이드엔피,콜레스테롤,소듐하이알루로네이트",

    "에스트라 아토베리어365 하이드로 수딩크림":
        "글리세린,스쿠알란,베타인,디메티콘,세라마이드엔피,베타-글루칸,소듐하이알루로네이트",

    "에스트라 아토베리어365 로션":
        "글리세린,디메티콘,스쿠알란,베타인,나이아신아마이드,세라마이드엔피,토코페롤",

    "에스트라 아토베리어365 세라-히알 속수분 앰플":
        "글리세린,나이아신아마이드,베타인,판테놀,소듐하이알루로네이트,세라마이드엔피,토코페롤",

    "일리윤 세라마이드 아토 집중크림":
        "글리세린,디메티콘,콜레스테롤,스쿠알란,마데카소사이드,토코페롤,세라마이드엔피",

    "일리윤 세라마이드 아토 젠틀 스킨 클렌저":
        "스쿠알란,마데카소사이드,세라마이드엔피,토코페롤"
}

for name, items in PARTIAL.items():

    if name in real:

        real[name]["ingredients"] = parse(items)

# =====================================
# 실제 제품 사진 27개
# =====================================

PHOTOS = {
    "에스트라 아토베리어365 크림":
        "https://cdn-image.oliveyoung.com/slicedImg/Designbook/24_0719_en/240719_en8_img2ccf5b242-6ff9-4baa-aecc-438ffb81226a.png",

    "에스트라 아토베리어365 로션":
        "https://image-optimizer-reg.production.sephora-asia.net/images/product_images/1_Product_8809925181724-AESTURA-Atobarrier365-Lotion-90ml_05ef211da470dc3610e7fa937369a4bdfe6a4bb1_1751626780.png",

    "에스트라 아토베리어365 캡슐 토너":
        "https://luxiface.com/cdn/shop/files/aestura-atobarrier-365-capsule-toner-300ml-7893-1_1800x1800.jpg?v=1781612649",

    "에스트라 아토베리어365 하이드로 수딩크림":
        "https://cdn11.bigcommerce.com/s-hwo2s3k4l6/images/stencil/1280x1280/products/793/5302/1__76473.1756039947.png?c=2",

    "토리든 다이브인 저분자 히알루론산 세럼":
        "https://cosmetis.com/media/catalog/product/6/a/6a438236f1965_2_1.png",

    "토리든 다이브인 수딩 크림":
        "https://skinko-perth.myshopify.com/cdn/shop/files/TORRIDENDiveInLowMolecularHyaluronicAcidSoothingCreamPerthkoreanskincareskinko_4.jpg?v=1721796710&width=1946",

    "라운드랩 1025 독도 토너":
        "https://img.91app.com/webapi/imagesV3/Original/SalePage/11037139/0/639138452285730000?v=1",

    "라운드랩 자작나무 수분 선크림":
        "https://img06.weeecdn.com/product/image/673/260/1A150A3969840BBC.png%21c750x0.jpeg",

    "아누아 어성초 77 수분 진정 토너":
        "https://arbeauty.es/1310-large_default/anua-tonico-facial-heartleaf-77-soothing-toner.jpg",

    "아누아 어성초 80 수분 진정 앰플":
        "https://kselect-shop.com/cdn/shop/files/Se3a63435c9d9477b84385003a7bc8bceW.jpg?v=1747756454",

    "일리윤 세라마이드 아토 집중크림":
        "https://static.megamart.com/product/image/1191/11914006/11914006_1_960.jpg",

    "메디힐 티트리 트러블 패드":
        "https://img06.weeecdn.com/item/image/745/387/296360F06FCDC50.jpeg",

    "라로슈포제 시카플라스트 밤 B5+":
        "https://s3.ap-southeast-1.amazonaws.com/assets.femaledaily.com/images/post/imgfdn-c83f3682-8422-4679-a865-0a4836352ffd.jpg",

    "세타필 젠틀 스킨 클렌저":
        "https://image.oliveyoung.co.kr/cfimages/cf-goods/uploads/images/thumbnails/10/0000/0016/A00000016399916ko.jpg?QT=85&SF=webp",

    "닥터지 레드 블레미쉬 클리어 수딩 크림":
        "https://shop2.daumcdn.net/thumb/R500x500/?fname=http%3A%2F%2Fshop2.daumcdn.net%2Fshophow%2Fp%2FK34635882385.jpg%3Fut%3D20251212055218",

    "닥터지 그린 마일드 업 선 플러스":
        "https://glowyskinkosova.com/cdn/shop/products/Screenshot2021-07-16at9.37.01PM.png?v=1692808661&width=416",

    "라네즈 크림 스킨":
        "https://us.laneige.com/cdn/shop/files/CS1.5ADPDP11000x1000copy-100.jpg?v=1710259210&width=1920",

    "이니스프리 그린티 씨드 히알루론산 세럼":
        "https://vn.innisfree.com/cdn/shop/files/6_133811b4-1622-4bc0-9958-bae889029014.jpg?v=1767087104",

    "코스알엑스 어드밴스드 스네일 96 뮤신 파워 에센스":
        "https://koreashopabc.com/cdn/shop/files/4012254934.jpg?v=1772283417&width=2000",

    "스킨1004 마다가스카르 센텔라 앰플":
        "https://peachesandcremeshop.com/cdn/shop/files/Skin1004-01-01-55ML.jpg?v=1752761403&width=720",

    "마녀공장 퓨어 클렌징 오일":
        "https://bbcream.ru/images/detailed/121/Manyo_Factory_Pure_Cleansing_Oil_32yk-6q.png",

    "바이오더마 센시비오 H2O":
        "https://lottemartzetta.com/images-v3/932dcbc7-fca8-4d43-bcde-f73d1ce3cc7d/b1eb5870-347b-489c-a09f-8d757f962fad/500x500.jpg",

    "세라비 모이스처라이징 크림":
        "https://thumbnail.coupangcdn.com/thumbnails/remote/q89/image/vendor_inventory/images/2019/11/21/9/6/55e228ef-f828-4680-a102-d7508dc0f834.jpg",

    "키엘 울트라 훼이셜 크림":
        "https://images.ctfassets.net/a2zekjpkox83/6bhXaiCGJ5rWsCLLcP8fi7/34d193c7d40308febf05ab23fa5ce857/3605975028799_Kiehls_UltraFacialCream_125ml_DayCream_FrontPackShot_1500x1500px_Rosehip.png?fm=webp&q=75&w=2560",

    "바닐라코 클린 잇 제로 클렌징 밤 오리지널":
        "https://www.koreanistas.com/cdn/shop/files/banila-co-clean-it-zero-cleansing-balm-webp_690x690.webp?v=1743686284",

    "달바 화이트 트러플 퍼스트 스프레이 세럼":
        "https://www.yeppo.fi/cdn/shop/files/100ml.webp?v=1759473526",

    "스킨푸드 캐롯 카로틴 카밍 워터 패드":
        "https://storage.monocil.jp/item_images/410392ba-fe81-48b8-acb0-e588faeeb86f.jpg"
}

# =====================================
# 세션 상태 및 사이드바
# =====================================

if "profile" not in st.session_state:

    st.session_state.profile = {}

if "favorites" not in st.session_state:

    st.session_state.favorites = []

products = {
    **demo,
    **real
}

brands = sorted({
    p["brand"] for p in real.values()
})

kinds = sorted({
    p["type"] for p in products.values()
})

st.sidebar.title("🌿 COSMETIC LAB")

menu = st.sidebar.radio(
    "메뉴 선택",
    [
        "홈",
        "맞춤형 화장품 찾기",
        "실제 화장품 검색",
        "화장품 분석",
        "개인별 주의 성분",
        "관심 제품"
    ]
)

st.sidebar.divider()

avoid = st.sidebar.multiselect(
    "개인별 주의 성분",
    sorted(ING)
)

extra = st.sidebar.text_input(
    "기타 주의 성분",
    placeholder="쉼표로 구분"
)

targets = list(dict.fromkeys(
    avoid + parse(extra)
))

st.sidebar.info(
    "실제 제품은 검색 후보이며 "
    "가상 제품은 교육용 데이터입니다."
)

# =====================================
# 공통 함수
# =====================================

def photo(name):

    if name in PHOTOS:

        st.image(
            PHOTOS[name],
            width=150
        )

        st.caption("외부 제품 참고 이미지")

    else:

        st.caption("🧴 제품 이미지 미등록")


def price_text(p):

    if p["price"] is None:

        return "가격 미확인"

    return f'{p["price"]:,}원'


def source_text(p):

    return (
        "실제 제품 후보"
        if p["real"]
        else "가상 제품"
    )


def match_avoid(items, targets):

    targets = {
        norm(x) for x in targets
    }

    return [
        x for x in items
        if norm(x) in targets
        or (
            "세라마이드" in targets
            and norm(x).startswith("세라마이드")
        )
    ]


def personal(p, target=None):

    target = targets if target is None else target

    found = match_avoid(
        p["ingredients"], target
    )

    st.subheader("개인별 주의 성분")

    if found:

        st.warning(
            "등록한 주의 성분명 일치: "
            + ", ".join(found)
        )

    elif not target:

        st.info("주의 성분을 설정하세요.")

    else:

        st.info(
            "등록 목록에서 일치하는 성분명이 "
            "발견되지 않았습니다."
        )

    st.caption(
        "전성분을 확인해야 하며 "
        "알레르기 안전성을 보장하지 않습니다."
    )


def analyze(p, target=None):

    items = p["ingredients"]

    if items:

        rows = []

        for x in items:

            func, desc = ING.get(
                norm(x),
                ("정보 없음", "미등록 성분")
            )

            rows.append({
                "성분명": x,
                "기능": func,
                "설명": desc
            })

        st.dataframe(
            pd.DataFrame(rows),
            hide_index=True,
            use_container_width=True
        )

    else:

        st.info(
            "등록된 성분 정보가 없습니다. "
            "공식 제품 라벨을 확인해주세요."
        )

    if p["real"]:

        st.caption(
            "일부 성분 또는 미등록 정보이며 "
            "전성분을 별도로 확인해야 합니다."
        )

    personal(p, target)


def eco_analysis(p):

    st.subheader("환경 정보")

    if p["ingredients"]:

        rows = []

        for x in p["ingredients"]:

            category, desc = ENV.get(
                norm(x),
                ("정보 부족", "추가 자료 확인 필요")
            )

            rows.append({
                "성분명": x,
                "환경적 특성": category,
                "상세 설명": desc
            })

        df = pd.DataFrame(rows)

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

        st.bar_chart(
            df["환경적 특성"].value_counts()
        )

    else:

        st.info("환경 분석 자료 미등록")

    st.write(
        "제품 환경 속성:",
        ", ".join(p["eco"]) or "미확인"
    )

    st.caption(
        "제품의 친환경성이나 환경 위험도를 "
        "판정하는 결과가 아닙니다."
    )


def eco_status(p, pref):

    names = [
        norm(x)
        for x in p["ingredients"]
    ]

    if pref == ECO[0]:

        found = any(
            ENV.get(x, ("", ""))[0]
            == "생분해성 검토"
            for x in names
        )

        return True if found else (
            None if p["real"] else False
        )

    if pref == ECO[1]:

        if any(
            ENV.get(x, ("", ""))[0]
            == "수생 환경 검토"
            for x in names
        ):

            return False

        return None if p["real"] else True

    if pref == ECO[2]:

        if "폴리에틸렌" in names:

            return False

        return None if p["real"] else True

    if pref in p["eco"]:

        return True

    return None if p["real"] else False


def budget_ok(p, budget):

    if budget == "제한 없음":

        return True

    if p["price"] is None:

        return None

    x = p["price"]

    return {
        "1만 원 미만": x < 10000,
        "1만~2만 원 미만": 10000 <= x < 20000,
        "2만~3만 원 미만": 20000 <= x < 30000,
        "3만 원 이상": x >= 30000
    }[budget]


def favorite(name, key):

    saved = name in st.session_state.favorites

    if st.button(
        "관심 제품 해제" if saved
        else "⭐ 관심 제품 저장",
        key=key
    ):

        if saved:

            st.session_state.favorites.remove(name)

        else:

            st.session_state.favorites.append(name)

        st.rerun()


def show_product(name, key, target=None):

    p = products[name]

    photo(name)

    st.subheader(name)

    st.caption(
        f'{source_text(p)} | '
        f'{p["type"]} | '
        f'{price_text(p)}'
    )

    st.write(
        "**주요 검색 기능:**",
        ", ".join(p["functions"])
    )

    favorite(name, key)

    if p["url"]:

        st.link_button(
            "브랜드 홈페이지",
            p["url"]
        )

    tab1, tab2 = st.tabs([
        "성분 및 주의사항",
        "환경 정보"
    ])

    with tab1:

        analyze(p, target)

    with tab2:

        eco_analysis(p)

# =====================================
# 제품 검색 알고리즘
# =====================================

def search_results(database, profile, key):

    funcs = profile.get("functions", [])

    prefs = profile.get("eco", [])

    target = list(dict.fromkeys(
        targets + profile.get("avoid", [])
    ))

    results = []

    for name, p in database.items():

        category = profile.get("type", "전체")

        brand = profile.get("brand", "전체")

        keyword = profile.get("keyword", "")

        if category not in ["전체", p["type"]]:

            continue

        if brand not in ["전체", p["brand"]]:

            continue

        if keyword.casefold() not in name.casefold():

            continue

        if match_avoid(p["ingredients"], target):

            continue

        if (
            target
            and p["real"]
            and not profile.get("include_unknown", True)
        ):

            continue

        bm = budget_ok(
            p,
            profile.get("budget", "제한 없음")
        )

        if bm is False:

            continue

        if (
            bm is None
            and not profile.get("include_unknown", True)
        ):

            continue

        fm = [
            x for x in funcs
            if x in p["functions"]
        ]

        if funcs and not fm:

            continue

        em = [
            x for x in prefs
            if eco_status(p, x) is True
        ]

        unknown = [
            x for x in prefs
            if eco_status(p, x) is None
        ]

        if profile.get("strict_eco", False):

            if len(em) != len(prefs):

                continue

        fw = profile.get("fw", 5)

        ew = profile.get("ew", 5)

        denominator = (
            fw * len(funcs)
            + ew * len(prefs)
        )

        numerator = (
            fw * len(fm)
            + ew * len(em)
        )

        score = (
            round(100 * numerator / denominator)
            if denominator
            else None
        )

        results.append(
            (name, p, score, fm, em, unknown, bm)
        )

    sort = st.selectbox(
        "제품 정렬",
        [
            "조건 일치율 높은 순",
            "제품명 가나다순",
            "브랜드 가나다순",
            "등록 가격 낮은 순"
        ],
        key=key + "_sort"
    )

    if sort == "제품명 가나다순":

        results.sort(key=lambda r: r[0])

    elif sort == "브랜드 가나다순":

        results.sort(
            key=lambda r: (r[1]["brand"], r[0])
        )

    elif sort == "등록 가격 낮은 순":

        results.sort(
            key=lambda r: (
                r[1]["price"] is None,
                r[1]["price"] or 0
            )
        )

    else:

        results.sort(
            key=lambda r: -(r[2] or 0)
        )

    st.metric(
        "검색된 제품",
        f"{len(results)}개"
    )

    st.caption(
        "조건 일치율은 검색 분류와 확인된 조건의 "
        "일치 정도이며 효능이나 안전성 점수가 아닙니다."
    )

    if not results:

        st.warning(
            "조건과 일치하는 제품이 없습니다. "
            "검색 조건을 조정해주세요."
        )

        return

    page_count = (
        (len(results) - 1) // 12 + 1
    )

    page = st.selectbox(
        "페이지",
        list(range(1, page_count + 1)),
        key=key + "_page"
    )

    for name, p, score, fm, em, unknown, bm in (
        results[(page-1)*12:page*12]
    ):

        with st.container(border=True):

            col1, col2, col3 = st.columns(
                [1, 3, 1]
            )

            with col1:

                photo(name)

            with col2:

                st.subheader(name)

                st.caption(
                    f'{source_text(p)} | '
                    f'{p["type"]} | '
                    f'{price_text(p)}'
                )

                st.write(
                    "**검색 기능:**",
                    ", ".join(p["functions"])
                )

                if funcs:

                    st.write(
                        "일치 기능:",
                        ", ".join(fm) or "없음"
                    )

                if prefs:

                    st.write(
                        "환경 조건:",
                        ", ".join(em) or "확인된 일치 없음"
                    )

                if unknown:

                    st.caption(
                        "환경 정보 미확인: "
                        + ", ".join(unknown)
                    )

                if bm is None:

                    st.caption(
                        "실제 가격과 예산 일치 여부 미확인"
                    )

                if p["real"] and target:

                    st.warning(
                        "주의 성분 포함 여부는 전성분을 "
                        "별도로 확인해야 합니다."
                    )

                if p["url"]:

                    st.link_button(
                        "브랜드 홈페이지",
                        p["url"]
                    )

            with col3:

                if score is not None:

                    st.metric(
                        "조건 일치율",
                        f"{score}%"
                    )

                    st.progress(score / 100)

            favorite(
                name,
                key + "_fav_" + name
            )

            with st.expander(
                "상세 성분 및 환경 정보"
            ):

                analyze(p, target)

                eco_analysis(p)

# =====================================
# 공통 제목
# =====================================

st.title("🌿 COSMETIC LAB")

st.caption(
    "화장품 성분과 환경 정보를 이해하는 소비 플랫폼"
)

# =====================================
# 1. 홈
# =====================================

if menu == "홈":

    st.header("나의 피부부터 지구의 환경까지")

    a, b, c, d = st.columns(4)

    a.metric("실제 제품 후보", len(real))

    b.metric("브랜드", len(brands))

    c.metric("성분 데이터", len(ING))

    d.metric("환경 정보", len(ENV))

    st.divider()

    c1, c2 = st.columns(2)

    with c1:

        st.subheader("👤 맞춤형 화장품 찾기")

        st.write(
            "사용자의 소비 기준과 검색 조건에 맞는 "
            "제품 후보를 탐색합니다."
        )

        st.subheader("🔎 실제 화장품 검색")

        st.write(
            "다양한 브랜드와 실제 제품을 "
            "사진과 함께 확인합니다."
        )

    with c2:

        st.subheader("🔬 성분 분석")

        st.write(
            "화장품 성분의 기능과 환경적 특성을 확인합니다."
        )

        st.subheader("🛡️ 주의 성분 확인")

        st.write(
            "사용자가 확인하고 싶은 성분을 비교합니다."
        )

    st.info(
        "왼쪽 메뉴에서 원하는 기능을 선택하세요."
    )

    st.caption(
        "실제 제품명 및 성분과 가격은 "
        "최신 공식 자료로 확인해야 합니다."
    )

# =====================================
# 2. 맞춤형 화장품 찾기
# =====================================

elif menu == "맞춤형 화장품 찾기":

    st.header("나만의 화장품 소비 기준")

    old = st.session_state.profile

    with st.form("survey"):

        st.subheader("STEP 1. 피부 유형")

        skin = st.radio(
            "피부 유형 (참고용)",
            [
                "건성",
                "지성",
                "복합성",
                "민감성",
                "모르겠음"
            ]
        )

        st.subheader("STEP 2. 원하는 기능")

        funcs = st.multiselect(
            "기능 선택",
            FUNCTIONS,
            default=old.get("functions", [])
        )

        kind = st.selectbox(
            "제품 종류",
            ["전체"] + kinds
        )

        st.subheader("STEP 3. 주의 성분")

        av = st.multiselect(
            "확인하고 싶은 성분",
            sorted(ING),
            default=old.get("avoid", [])
        )

        st.subheader("STEP 4. 환경적 가치")

        ep = st.multiselect(
            "중요하게 생각하는 환경 조건",
            ECO,
            default=old.get("eco", [])
        )

        st.subheader("STEP 5. 가격대")

        budget = st.radio(
            "희망 가격대",
            BUDGETS
        )

        st.subheader("STEP 6. 중요도 설정")

        fw = st.slider(
            "성분 기능 중요도",
            0, 10, 5
        )

        ew = st.slider(
            "환경적 가치 중요도",
            0, 10, 5
        )

        strict = st.checkbox(
            "모든 환경 조건 확인 필요"
        )

        unknown = st.checkbox(
            "가격·성분 미확인 후보도 표시",
            value=True
        )

        scope = st.radio(
            "검색 범위",
            [
                "실제 제품 후보",
                "가상 제품"
            ]
        )

        submitted = st.form_submit_button(
            "맞춤형 제품 분석 시작",
            use_container_width=True
        )

    if submitted:

        st.session_state.profile = {

            "skin": skin,

            "functions": funcs,

            "type": kind,

            "avoid": av,

            "eco": ep,

            "budget": budget,

            "fw": fw,

            "ew": ew,

            "strict_eco": strict,

            "include_unknown": unknown,

            "scope": scope
        }

    profile = st.session_state.profile

    if profile:

        st.divider()

        st.header("📊 맞춤형 분석 결과")

        st.write(
            "선택한 피부 유형:",
            profile["skin"]
        )

        st.caption(
            "피부 유형은 참고용이며 "
            "피부 진단 또는 적합성 판정에 "
            "사용하지 않습니다."
        )

        database = (
            real
            if profile["scope"] == "실제 제품 후보"
            else demo
        )

        search_results(
            database,
            profile,
            "survey"
        )

# =====================================
# 3. 실제 화장품 검색
# =====================================

elif menu == "실제 화장품 검색":

    st.header("🔎 실제 화장품 검색")

    old = st.session_state.profile

    keyword = st.text_input(
        "제품명 검색",
        placeholder="예: 토리든, 독도, 선크림"
    )

    c1, c2 = st.columns(2)

    with c1:

        brand = st.selectbox(
            "브랜드",
            ["전체"] + brands
        )

    with c2:

        kind = st.selectbox(
            "제품 종류",
            ["전체"] + kinds
        )

    funcs = st.multiselect(
        "원하는 기능",
        FUNCTIONS,
        default=old.get("functions", [])
    )

    av = st.multiselect(
        "주의 성분",
        sorted(ING),
        default=old.get("avoid", [])
    )

    ep = st.multiselect(
        "환경적 가치",
        ECO,
        default=old.get("eco", [])
    )

    budget = st.selectbox(
        "가격대",
        BUDGETS,
        index=BUDGETS.index(
            old.get("budget", "제한 없음")
        )
    )

    unknown = st.checkbox(
        "미확인 후보 표시",
        value=True
    )

    strict = st.checkbox(
        "모든 환경 조건 확인 필요"
    )

    search_results(
        real,
        {
            "keyword": keyword,
            "brand": brand,
            "type": kind,
            "functions": funcs,
            "avoid": av,
            "eco": ep,
            "budget": budget,
            "include_unknown": unknown,
            "strict_eco": strict,
            "fw": old.get("fw", 5),
            "ew": old.get("ew", 5)
        },
        "real_search"
    )

# =====================================
# 4. 화장품 분석
# =====================================

elif menu == "화장품 분석":

    st.header("🔬 화장품 성분 분석")

    kind = st.selectbox(
        "제품 종류",
        ["전체"] + kinds
    )

    options = [
        name for name, p in products.items()
        if kind == "전체"
        or p["type"] == kind
    ]

    name = st.selectbox(
        "분석할 화장품",
        sorted(options)
    )

    show_product(
        name,
        "analysis_fav"
    )

# =====================================
# 5. 개인별 주의 성분
# =====================================

elif menu == "개인별 주의 성분":

    st.header("🛡️ 개인별 주의 성분")

    if not targets:

        st.info(
            "왼쪽 사이드바에서 "
            "확인할 성분을 선택해주세요."
        )

    else:

        st.write(
            "설정한 주의 성분:",
            ", ".join(targets)
        )

        rows = []

        for name, p in products.items():

            found = match_avoid(
                p["ingredients"],
                targets
            )

            if found:

                status = "일치 성분명 있음"

            elif p["real"]:

                status = "전성분 확인 필요"

            else:

                status = "가상 목록에서 일치 없음"

            rows.append({
                "제품명": name,
                "구분": source_text(p),
                "결과": status,
                "일치 성분": ", ".join(found)
            })

        df = pd.DataFrame(rows)

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

        st.bar_chart(
            df["결과"].value_counts()
        )

        st.caption(
            "일치 성분명이 없다는 것은 "
            "알레르기 안전성을 보장하지 않습니다."
        )

# =====================================
# 6. 관심 제품
# =====================================

elif menu == "관심 제품":

    st.header("⭐ 나의 관심 제품")

    if not st.session_state.favorites:

        st.info(
            "아직 저장한 관심 제품이 없습니다."
        )

    else:

        for name in list(
            st.session_state.favorites
        ):

            if name in products:

                with st.container(border=True):

                    show_product(
                        name,
                        "saved_" + name
                    )

    st.caption(
        "관심 제품은 현재 접속 세션에서만 저장됩니다."
    )

# =====================================
# 참고 자료 및 하단 정보
# =====================================

st.divider()

with st.expander("📚 참고 자료 및 데이터 안내"):

    st.markdown(
        "[대한화장품협회 성분사전]"
        "(https://kcia.or.kr/cid/)"
    )

    st.markdown(
        "[PubChem 화학물질 데이터베이스]"
        "(https://pubchem.ncbi.nlm.nih.gov/)"
    )

    st.markdown(
        "[유럽화학물질청 ECHA]"
        "(https://echa.europa.eu/)"
    )

    st.write(
        "실제 화장품 데이터베이스와 실시간 "
        "연동되어 있지 않습니다. "
        "제품명, 성분, 가격 및 환경 인증은 "
        "공식 자료로 확인해야 합니다."
    )

    st.write(
        "외부 이미지 접근이 제한될 수 있으며 "
        "공개 배포 시 이미지 이용 권한을 확인해야 합니다."
    )

st.caption(
    "COSMETIC LAB | Sustainable Beauty & Chemistry"
)
