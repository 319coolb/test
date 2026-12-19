
import streamlit as st
import pandas as pd
import re

# =====================================
# 1. 페이지 설정
# =====================================

st.set_page_config(
    page_title="COSMETIC LAB",
    page_icon="🌿",
    layout="wide"
)

# 글씨 색상 오류 방지를 위해 기본 테마 사용

# =====================================
# 2. 성분 데이터베이스
# =====================================

ingredients = {
    "글리세린": ("보습", "피부 수분 유지에 사용"),
    "히알루론산": ("보습", "물과 결합하는 고분자 보습 성분"),
    "세라마이드": ("피부 장벽 보호", "피부 장벽의 지질과 관련된 성분군"),
    "판테놀": ("진정", "보습 및 피부 컨디셔닝"),
    "나이아신아마이드": ("미백", "비타민 B3 유도체"),
    "병풀추출물": ("진정", "피부 컨디셔닝에 사용되는 식물 추출물"),
    "마데카소사이드": ("진정", "병풀 유래 피부 컨디셔닝 성분"),
    "알란토인": ("진정", "피부 보호 및 컨디셔닝"),
    "살리실산": ("각질 관리", "각질 관리에 사용"),
    "스쿠알란": ("보습", "피부를 부드럽게 하는 유연제"),
    "베타인": ("보습", "피부 수분 유지"),
    "향료": ("향 부여", "제품에 향을 부여하는 성분 또는 혼합물"),
    "에탄올": ("용매", "다른 성분을 녹이는 용매"),
    "토코페롤": ("항산화", "항산화에 사용되는 비타민 E"),
    "디메티콘": ("피부 보호", "피부 컨디셔닝에 쓰이는 실리콘"),
    "폴리에틸렌": ("제형 조절", "제품의 질감 조절"),
    "옥시벤존": ("자외선 차단", "자외선 흡수"),
    "옥티녹세이트": ("자외선 차단", "자외선 흡수"),
    "세라마이드엔피": ("피부 장벽 보호", "세라마이드의 한 종류"),
    "콜레스테롤": ("피부 장벽 보호", "피부 장벽의 지질 관련 성분"),
    "소듐하이알루로네이트": ("보습", "히알루론산의 나트륨염"),
    "베타-글루칸": ("보습", "피부 컨디셔닝에 쓰이는 다당류"),
    "정제수": ("용매", "화장품의 기본 용매"),
    "부틸렌글라이콜": ("보습", "보습제 및 용매"),
    "프로판다이올": ("보습", "보습제 및 용매"),
    "징크옥사이드": ("자외선 차단", "무기 자외선 차단 성분"),
    "티타늄디옥사이드": ("자외선 차단", "무기 자외선 차단 성분 또는 색소"),
    "세테아릴알코올": ("제형 조절", "지방알코올로 제형 안정에 사용"),
    "페녹시에탄올": ("보존", "제품 보존에 사용"),
    "페트롤라툼": ("보습", "수분 증발 감소에 사용"),
    "카프릴릭/카프릭트라이글리세라이드": (
        "피부 보호", "피부를 부드럽게 하는 유연제"
    )
}

functions = [
    "보습", "진정", "피부 장벽 보호",
    "각질 관리", "미백", "항산화",
    "자외선 차단", "세정",
    "피부 보호", "피부 관리"
]

aliases = {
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
    "aqua": "정제수",
    "petrolatum": "페트롤라툼"
}

# =====================================
# 3. 환경 정보
# =====================================

environment = {
    "글리세린": (
        "생분해성 검토",
        "생분해 관련 자료를 확인할 수 있는 성분"
    ),
    "히알루론산": (
        "생분해성 검토",
        "고분자의 생물학적 분해 조건 확인 필요"
    ),
    "에탄올": (
        "생분해성 검토",
        "생분해 및 배출 농도를 함께 고려"
    ),
    "베타인": (
        "생분해성 검토",
        "생분해 관련 시험자료 확인 가능"
    ),
    "스쿠알란": (
        "원료 공급망",
        "원료 유래와 생산 공정 확인 필요"
    ),
    "병풀추출물": (
        "원료 공급망",
        "재배 및 추출 과정의 환경 영향 확인 필요"
    ),
    "향료": (
        "추가 확인 필요",
        "개별 구성 성분의 환경 정보 필요"
    ),
    "살리실산": (
        "수생 환경 검토",
        "배출량 및 노출 조건에 따른 영향 확인 필요"
    ),
    "디메티콘": (
        "환경 잔류 검토",
        "고분자의 환경 거동 및 분해 특성 확인 필요"
    ),
    "폴리에틸렌": (
        "환경 잔류 검토",
        "고체 미세플라스틱 형태인지 확인 필요"
    ),
    "옥시벤존": (
        "수생 환경 검토",
        "수생 생태계 관련 자료 및 규제 확인 필요"
    ),
    "옥티녹세이트": (
        "수생 환경 검토",
        "수생 생태계 관련 자료 및 규제 확인 필요"
    )
}

eco_options = [
    "생분해성 성분 정보",
    "수생 환경 검토 성분 제외",
    "폴리에틸렌 제외",
    "재활용 가능한 포장",
    "동물복지 관련 인증"
]

# =====================================
# 4. 공통 데이터 처리 함수
# =====================================

def normalize(name):
    name = name.strip().casefold()
    return aliases.get(name, name)


def parse_ingredients(raw):
    return list(dict.fromkeys(
        normalize(x)
        for x in re.split(r"[,;\n，]+", raw)
        if x.strip()
    ))


def make_product(
    category,
    funcs,
    items=None,
    price=None,
    eco=None,
    brand="",
    url="",
    real=False,
    complete=False
):
    return {
        "type": category,
        "functions": funcs,
        "ingredients": items or [],
        "price": price,
        "eco": eco or [],
        "brand": brand,
        "url": url,
        "real": real,
        "complete": complete
    }


# =====================================
# 5. 가상 제품 데이터베이스
# =====================================

demo_products = {
    "히알루론 수분 크림": make_product(
        "크림", ["보습", "피부 장벽 보호"],
        ["히알루론산", "글리세린", "세라마이드", "스쿠알란"],
        18000, ["재활용 가능한 포장"]
    ),

    "시카 진정 세럼": make_product(
        "세럼", ["진정", "보습"],
        ["병풀추출물", "마데카소사이드", "판테놀", "알란토인"],
        22000, ["재활용 가능한 포장"]
    ),

    "브라이트닝 앰플": make_product(
        "앰플", ["미백", "보습", "항산화"],
        ["나이아신아마이드", "글리세린", "토코페롤"],
        28000
    ),

    "약산성 보습 토너": make_product(
        "토너", ["보습", "진정"],
        ["베타인", "글리세린", "판테놀"],
        9500, ["재활용 가능한 포장"]
    ),

    "각질 케어 토너": make_product(
        "토너", ["각질 관리"],
        ["살리실산", "글리세린", "에탄올"],
        15000
    ),

    "세라마이드 장벽 크림": make_product(
        "크림", ["보습", "진정", "피부 장벽 보호"],
        ["세라마이드", "판테놀", "스쿠알란", "글리세린"],
        32000, ["재활용 가능한 포장"]
    ),

    "데일리 모이스처 로션": make_product(
        "로션", ["보습", "항산화"],
        ["글리세린", "베타인", "향료", "토코페롤", "디메티콘"],
        12000
    ),

    "수분 진정 앰플": make_product(
        "앰플", ["보습", "진정"],
        ["히알루론산", "병풀추출물", "알란토인"],
        19000, ["재활용 가능한 포장"]
    ),

    "데일리 선크림": make_product(
        "선크림", ["자외선 차단", "보습"],
        ["옥시벤존", "옥티녹세이트", "글리세린", "디메티콘"],
        25000
    ),

    "스크럽 클렌저": make_product(
        "클렌저", ["각질 관리", "세정"],
        ["폴리에틸렌", "글리세린", "향료"],
        8000
    )
}

# =====================================
# 6. 실제 화장품 데이터베이스
# =====================================

# 제품명 및 기능은 검색용 후보 데이터입니다.
# 실제 판매 여부, 전성분 및 가격은 별도 확인이 필요합니다.

catalog = """에스트라|아토베리어365 크림|크림|보습,피부 장벽 보호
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

brand_urls = {
    "에스트라": "https://www.aestura.com/",
    "라운드랩": "https://roundlab.co.kr/",
    "토리든": "https://torriden.com/",
    "아누아": "https://anua.kr/",
    "일리윤": "https://www.illiyoon.com/",
    "메디힐": "https://medihealshop.com/",
    "메디큐브": "https://themedicube.co.kr/",
    "닥터지": "https://www.dr-g.co.kr/",
    "라네즈": "https://www.laneige.com/kr/ko/",
    "이니스프리": "https://www.innisfree.com/",
    "코스알엑스": "https://www.cosrx.com/",
    "스킨1004": "https://skin1004.com/",
    "조선미녀": "https://beautyofjoseon.com/",
    "믹순": "https://mixsoon.co.kr/",
    "아비브": "https://abib.com/",
    "넘버즈인": "https://numbuzin.com/",
    "바이오더마": "https://www.bioderma.com/",
    "세라비": "https://www.cerave.com/",
    "키엘": "https://www.kiehls.com/",
    "더오디너리": "https://theordinary.com/",
    "마녀공장": "https://manyo.co.kr/",
    "바닐라코": "https://banilaco.com/",
    "셀퓨전씨": "https://cellfusionc.co.kr/",
    "세타필": "https://www.cetaphil.com/",
    "라로슈포제": "https://www.laroche-posay.com/"
}

real_products = {}

for line in catalog.splitlines():

    brand, name, category, funcs = line.split("|")

    full_name = brand + " " + name

    real_products[full_name] = make_product(
        category,
        funcs.split(","),
        brand=brand,
        url=brand_urls.get(brand, ""),
        real=True
    )

# 일부 성분 참고 데이터 (전성분 아님, 재검증 필요)

partial_ingredients = {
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

for name, raw in partial_ingredients.items():

    if name in real_products:

        real_products[name]["ingredients"] = parse_ingredients(raw)

# =====================================
# 실제 화장품 이미지 데이터베이스
# =====================================

product_images = {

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


# 제품 이미지 표시 함수

def show_photo(name):

    image_url = product_images.get(name)

    if image_url:

        st.image(
            image_url,
            width=150
        )

        st.caption("제품 참고 이미지")

    else:

        st.caption("🧴 제품 이미지 미등록")

# =====================================
# 7. 세션 상태
# =====================================

if "favorites" not in st.session_state:
    st.session_state.favorites = []

if "profile" not in st.session_state:
    st.session_state.profile = {}

if "user_data" not in st.session_state:
    st.session_state.user_data = {}

if "direct_result" not in st.session_state:
    st.session_state.direct_result = None

for name, data in st.session_state.user_data.items():

    if name in real_products:

        real_products[name].update(data)

products = {
    **demo_products,
    **real_products
}

brands = sorted({
    p["brand"]
    for p in real_products.values()
})

categories = sorted({
    p["type"]
    for p in products.values()
})

budgets = [
    "제한 없음",
    "1만 원 미만",
    "1만~2만 원 미만",
    "2만~3만 원 미만",
    "3만 원 이상"
]

# =====================================
# 8. 사이드바
# =====================================

st.sidebar.title("🌿 COSMETIC LAB")


menu = st.sidebar.radio(
    "메뉴 선택",
    [
        "홈",
        "맞춤형 화장품 찾기",
        "실제 화장품 검색",
        "화장품 분석",
        "성분 검색",
        "개인별 주의 성분",
        "환경 영향 분석",
        "관심 제품"
    ]
)

st.sidebar.divider()

avoid = st.sidebar.multiselect(
    "주의 성분 설정",
    sorted(ingredients.keys())
)

custom_avoid = st.sidebar.text_input(
    "기타 주의 성분",
    placeholder="쉼표로 구분"
)

avoid_list = list(set(
    avoid + parse_ingredients(custom_avoid)
))

st.sidebar.info(
    "실제 제품은 미검증 검색 후보이며, "
    "가상 제품은 교육용 예시입니다."
)

# =====================================
# 9. 공통 분석 함수
# =====================================

def price_text(product):

    if product["price"] is None:
        return "가격 미확인"

    return f'{product["price"]:,}원'


def product_label(product):

    if product["real"]:
        return "실제 제품 후보"

    return "가상 제품"


def find_avoid(items, targets):

    targets = {
        normalize(x)
        for x in targets
    }

    return [
        x for x in items
        if normalize(x) in targets
        or (
            "세라마이드" in targets
            and normalize(x).startswith("세라마이드")
        )
    ]


def personal_check(product, targets=None):

    if targets is None:
        targets = avoid_list

    st.subheader("개인별 주의 성분")

    found = find_avoid(
        product["ingredients"],
        targets
    )

    if found:

        st.warning(
            "주의 성분명 일치: "
            + ", ".join(found)
        )

    elif not targets:

        st.info(
            "사이드바에서 주의 성분을 선택하세요."
        )

    else:

        st.info(
            "등록된 목록에서 일치 성분명이 "
            "발견되지 않았습니다. "
            "실제 전성분 확인이 필요합니다."
        )

    st.caption(
        "성분명 비교 결과는 알레르기 안전성을 "
        "보장하지 않습니다."
    )


def analyze(product, targets=None):

    rows = []

    for name in product["ingredients"]:

        category, description = ingredients.get(
            normalize(name),
            ("정보 없음", "등록되지 않은 성분")
        )

        rows.append({
            "성분명": name,
            "주요 기능": category,
            "성분 설명": description
        })

    if rows:

        st.dataframe(
            pd.DataFrame(rows),
            hide_index=True,
            use_container_width=True
        )

    else:

        st.info(
            "아직 성분 정보가 등록되지 않았습니다. "
            "제품 라벨의 전성분을 확인해주세요."
        )

    if product["real"]:

        if product["complete"]:

            st.caption("사용자가 입력한 전성분 정보")

        else:

            st.caption(
                "일부 성분 또는 미등록 정보입니다. "
                "공식 자료를 재확인해야 합니다."
            )

    personal_check(product, targets)


def eco_analysis(product):

    st.subheader("🌍 환경 영향 분석")

    rows = []

    for name in product["ingredients"]:

        category, description = environment.get(
            normalize(name),
            ("정보 부족", "추가 환경 자료 확인 필요")
        )

        rows.append({
            "성분명": name,
            "환경적 특성": category,
            "상세 설명": description
        })

    if rows:

        df = pd.DataFrame(rows)

        known = sum(
            normalize(x) in environment
            for x in product["ingredients"]
        )

        caution = sum(
            environment.get(normalize(x), ("", ""))[0]
            in ["수생 환경 검토", "환경 잔류 검토"]
            for x in product["ingredients"]
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "등록 성분",
            len(product["ingredients"])
        )

        col2.metric(
            "환경 정보 분류",
            known
        )

        col3.metric(
            "환경 검토 대상",
            caution
        )

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

        st.bar_chart(
            df["환경적 특성"].value_counts()
        )

    else:

        st.info("성분 미등록으로 환경 분석이 불가능합니다.")

    st.write(
        "제품별 환경 속성:",
        ", ".join(product["eco"])
        or "미확인"
    )

    st.caption(
        "환경 영향은 농도, 사용량, 배출 방식, "
        "생산 공정 등에 따라 달라집니다. "
        "제품의 친환경성을 판정하는 점수가 아닙니다."
    )


def favorite_button(name, key):

    saved = name in st.session_state.favorites

    label = (
        "관심 제품 해제"
        if saved
        else "⭐ 관심 제품 저장"
    )

    if st.button(label, key=key):

        if saved:

            st.session_state.favorites.remove(name)

        else:

            st.session_state.favorites.append(name)

        st.rerun()


def price_match(product, budget):

    price = product["price"]

    if budget == "제한 없음":
        return True

    if price is None:
        return None

    if budget == "1만 원 미만":
        return price < 10000

    if budget == "1만~2만 원 미만":
        return 10000 <= price < 20000

    if budget == "2만~3만 원 미만":
        return 20000 <= price < 30000

    if budget == "3만 원 이상":
        return price >= 30000

    return True


def eco_match(product, preference):

    names = [
        normalize(x)
        for x in product["ingredients"]
    ]

    if preference == "생분해성 성분 정보":

        return any(
            environment.get(x, ("", ""))[0]
            == "생분해성 검토"
            for x in names
        )

    if preference == "수생 환경 검토 성분 제외":

        if any(
            environment.get(x, ("", ""))[0]
            == "수생 환경 검토"
            for x in names
        ):

            return False

        if product["real"] or not names:

            return None

        return True

    if preference == "폴리에틸렌 제외":

        if "폴리에틸렌" in names:

            return False

        if product["real"] or not names:

            return None

        return True

    if preference in product["eco"]:

        return True

    if product["real"]:

        return None

    return False



def show_product(name, key, targets=None):

    product = products[name]

    show_photo(name)

    st.subheader(name)

    st.caption(
        f'{product_label(product)} | '
        f'{product["type"]} | '
        f'{price_text(product)}'
    )

    st.write(
        "검색 기능:",
        ", ".join(product["functions"])
    )

    favorite_button(name, key)

    if product["url"]:

        st.link_button(
            "브랜드 홈페이지",
            product["url"]
        )

    tab1, tab2 = st.tabs([
        "성분 및 주의사항",
        "환경 영향"
    ])

    with tab1:

        analyze(product, targets)

    with tab2:

        eco_analysis(product)


# =====================================
# 10. 제품 검색 알고리즘
# =====================================

def search_results(database, profile, key):

    results = []

    desired = profile.get("functions", [])

    preferences = profile.get("eco", [])

    targets = list(set(
        avoid_list + profile.get("avoid", [])
    ))

    for name, product in database.items():

        category = profile.get("type", "전체")
        brand = profile.get("brand", "전체")
        keyword = profile.get("keyword", "")

        if category != "전체":

            if product["type"] != category:
                continue

        if brand != "전체":

            if product["brand"] != brand:
                continue

        if keyword.casefold() not in name.casefold():

            continue

        # 주의 성분 필터링

        if find_avoid(
            product["ingredients"],
            targets
        ):

            continue

        if (
            targets
            and product["real"]
            and not profile.get("include_unknown", True)
        ):

            continue

        # 가격 필터링

        budget_result = price_match(
            product,
            profile.get("budget", "제한 없음")
        )

        if budget_result is False:

            continue

        if (
            budget_result is None
            and not profile.get("include_unknown", True)
        ):

            continue

        matched_functions = [
            x for x in desired
            if x in product["functions"]
        ]

        if desired and not matched_functions:

            continue

        matched_eco = [
            x for x in preferences
            if eco_match(product, x) is True
        ]

        unknown_eco = [
            x for x in preferences
            if eco_match(product, x) is None
        ]

        if profile.get("strict_eco", False):

            if len(matched_eco) != len(preferences):

                continue

        # 가중치 계산

        fw = profile.get("fw", 5)
        ew = profile.get("ew", 5)

        numerator = (
            len(matched_functions) * fw
            + len(matched_eco) * ew
        )

        denominator = (
            len(desired) * fw
            + len(preferences) * ew
        )

        score = (
            round(numerator / denominator * 100)
            if denominator > 0
            else None
        )

        results.append({
            "name": name,
            "product": product,
            "score": score,
            "functions": matched_functions,
            "eco": matched_eco,
            "unknown": unknown_eco,
            "budget_result": budget_result
        })

    # 정렬 기능

    sort_option = st.selectbox(
        "제품 정렬 방식",
        [
            "조건 일치율 높은 순",
            "제품명 가나다순",
            "브랜드 가나다순",
            "등록 가격 낮은 순"
        ],
        key=key + "_sort"
    )

    if sort_option == "조건 일치율 높은 순":

        results.sort(
            key=lambda x: -(x["score"] or 0)
        )

    elif sort_option == "제품명 가나다순":

        results.sort(
            key=lambda x: x["name"]
        )

    elif sort_option == "브랜드 가나다순":

        results.sort(
            key=lambda x: x["product"]["brand"]
        )

    else:

        results.sort(
            key=lambda x: (
                x["product"]["price"] is None,
                x["product"]["price"] or 0
            )
        )

    st.metric(
        "검색된 제품",
        f"{len(results)}개"
    )

    st.caption(
        "조건 일치율은 사용자가 선택한 검색 분류 및 "
        "확인된 조건의 일치 정도입니다. "
        "제품의 효능이나 안전성 점수가 아닙니다."
    )

    if not results:

        st.warning(
            "현재 조건에 일치하는 제품이 없습니다."
        )

        return

    # 페이지별로 12개씩 표시

    page_count = (len(results) - 1) // 12 + 1

    page = st.selectbox(
        "페이지 선택",
        list(range(1, page_count + 1)),
        key=key + "_page"
    )

    start = (page - 1) * 12

    for result in results[start:start + 12]:

        name = result["name"]

        product = result["product"]

        with st.container(border=True):

            
            photo_col, col1, col2 = st.columns([1, 3, 1])

            with photo_col:

                show_photo(name)


            with col1:

                st.subheader(name)

                st.caption(
                    f'{product_label(product)} | '
                    f'{product["type"]} | '
                    f'{price_text(product)}'
                )

                st.write(
                    "**검색 기능:**",
                    ", ".join(product["functions"])
                )

                if desired:

                    st.write(
                        "**일치 기능:**",
                        ", ".join(result["functions"])
                        or "없음"
                    )

                if preferences:

                    st.write(
                        "**일치 환경 조건:**",
                        ", ".join(result["eco"])
                        or "없음"
                    )

            with col2:

                if result["score"] is not None:

                    st.metric(
                        "조건 일치율",
                        f'{result["score"]}%'
                    )

                    st.progress(
                        result["score"] / 100
                    )

            if result["unknown"]:

                st.caption(
                    "환경 정보 미확인: "
                    + ", ".join(result["unknown"])
                )

            if result["budget_result"] is None:

                st.caption(
                    "실제 가격과 예산 일치 여부 미확인"
                )

            if product["real"] and targets:

                st.warning(
                    "주의 성분 포함 여부를 확정할 수 없습니다. "
                    "실제 전성분을 확인해야 합니다."
                )

            favorite_button(
                name,
                key + "_fav_" + name
            )

            if product["url"]:

                st.link_button(
                    "브랜드 홈페이지",
                    product["url"]
                )

            with st.expander("상세 성분 및 환경 정보"):

                analyze(product, targets)

                eco_analysis(product)


# =====================================
# 11. 홈 화면
# =====================================

st.title("🌿 COSMETIC LAB")

st.caption(
    "화장품 성분과 환경 정보를 이해하는 소비 플랫폼"
)

if menu == "홈":

    st.header("성분을 이해하고 정보를 비교하는 소비")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "실제 제품 후보",
        len(real_products)
    )

    col2.metric(
        "브랜드",
        len(brands)
    )

    col3.metric(
        "성분 데이터",
        len(ingredients)
    )

    col4.metric(
        "가상 제품",
        len(demo_products)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("👤 맞춤형 화장품 찾기")

        st.write(
            "사용자의 소비 기준을 설정하고 "
            "조건에 일치하는 제품을 검색합니다."
        )

        st.subheader("🔬 성분 분석")

        st.write(
            "화장품에 등록된 성분의 기능을 확인합니다."
        )

        st.subheader("🛡️ 주의 성분 확인")

        st.write(
            "사용자가 등록한 주의 성분을 확인합니다."
        )

    with col2:

        st.subheader("🌍 환경 영향 분석")

        st.write(
            "화장품 성분의 환경적 특성을 탐구합니다."
        )

        st.subheader("⚖️ 제품 비교")

        st.write(
            "여러 화장품의 공통 성분과 차이점을 비교합니다."
        )

        st.subheader("⭐ 관심 제품 저장")

        st.write(
            "관심 있는 제품을 저장하고 다시 확인합니다."
        )

    st.info(
        "왼쪽 메뉴에서 원하는 기능을 선택하세요. "
        "실제 제품 정보는 최신 공식 자료 확인이 필요합니다."
    )

# =====================================
# 12. 맞춤형 사용자 설문
# =====================================

elif menu == "맞춤형 화장품 찾기":

    st.header("나만의 화장품 소비 기준")

    old = st.session_state.profile

    with st.form("personal_survey"):

        st.subheader("STEP 1. 피부 유형")

        skin_options = [
            "건성", "지성", "복합성",
            "민감성", "모르겠음"
        ]

        skin = st.radio(
            "피부 유형을 선택하세요.",
            skin_options,
            index=skin_options.index(
                old.get("skin", "모르겠음")
            )
        )

        st.divider()

        st.subheader("STEP 2. 원하는 화장품 기능")

        desired_functions = st.multiselect(
            "원하는 기능을 선택하세요.",
            functions,
            default=old.get("functions", [])
        )

        category = st.selectbox(
            "화장품 종류",
            ["전체"] + categories
        )

        st.divider()

        st.subheader("STEP 3. 주의 성분")

        survey_avoid = st.multiselect(
            "확인하고 싶은 성분",
            sorted(ingredients.keys()),
            default=old.get("avoid", [])
        )

        st.divider()

        st.subheader("STEP 4. 환경적 가치")

        eco_preferences = st.multiselect(
            "중요하게 생각하는 환경 조건",
            eco_options,
            default=old.get("eco", [])
        )

        st.divider()

        st.subheader("STEP 5. 희망 가격대")

        budget = st.radio(
            "가격대를 선택하세요.",
            budgets,
            index=budgets.index(
                old.get("budget", "제한 없음")
            )
        )

        st.divider()

        st.subheader("STEP 6. 소비 가치 중요도")

        fw = st.slider(
            "기능의 중요도",
            0, 10, old.get("fw", 5)
        )

        ew = st.slider(
            "환경적 가치의 중요도",
            0, 10, old.get("ew", 5)
        )

        strict = st.checkbox(
            "모든 환경 조건이 확인된 제품만 표시"
        )

        include_unknown = st.checkbox(
            "미확인 실제 제품도 경고와 함께 표시",
            value=True
        )

        scope = st.radio(
            "검색할 제품",
            [
                "실제 제품 후보",
                "가상 제품 (교육용 시연)"
            ]
        )

        submitted = st.form_submit_button(
            "맞춤형 분석 시작",
            use_container_width=True
        )

    if submitted:

        st.session_state.profile = {
            "skin": skin,
            "functions": desired_functions,
            "type": category,
            "avoid": survey_avoid,
            "eco": eco_preferences,
            "budget": budget,
            "fw": fw,
            "ew": ew,
            "strict_eco": strict,
            "include_unknown": include_unknown,
            "scope": scope
        }

    profile = st.session_state.profile

    if profile:

        st.divider()

        st.header("📊 맞춤형 분석 결과")

        st.write(
            "**선택한 피부 유형:**",
            profile["skin"]
        )

        st.caption(
            "피부 유형은 참고 정보이며 "
            "피부 진단과 제품 적합성 판정은 하지 않습니다."
        )

        database = (
            real_products
            if profile["scope"] == "실제 제품 후보"
            else demo_products
        )

        search_results(
            database,
            profile,
            "survey"
        )

# =====================================
# 13. 실제 화장품 검색
# =====================================

elif menu == "실제 화장품 검색":

    st.header("🔎 실제 화장품 후보 탐색")

    profile = st.session_state.profile

    keyword = st.text_input(
        "화장품 이름 검색",
        placeholder="예: 토리든, 독도, 선크림"
    )

    col1, col2 = st.columns(2)

    with col1:

        selected_brand = st.selectbox(
            "브랜드",
            ["전체"] + brands
        )

    with col2:

        selected_category = st.selectbox(
            "제품 종류",
            ["전체"] + categories
        )

    desired_functions = st.multiselect(
        "원하는 검색 기능",
        functions,
        default=profile.get("functions", [])
    )

    selected_avoid = st.multiselect(
        "주의 성분",
        sorted(ingredients.keys()),
        default=profile.get("avoid", [])
    )

    selected_eco = st.multiselect(
        "환경적 가치",
        eco_options,
        default=profile.get("eco", [])
    )

    budget = st.selectbox(
        "가격대",
        budgets,
        index=budgets.index(
            profile.get("budget", "제한 없음")
        )
    )

    include_unknown = st.checkbox(
        "가격 및 성분 미확인 제품도 표시",
        value=True
    )

    strict = st.checkbox(
        "환경 조건을 모두 확인한 후보만 표시"
    )

    search_results(
        real_products,
        {
            "keyword": keyword,
            "brand": selected_brand,
            "type": selected_category,
            "functions": desired_functions,
            "avoid": selected_avoid,
            "eco": selected_eco,
            "budget": budget,
            "include_unknown": include_unknown,
            "strict_eco": strict,
            "fw": profile.get("fw", 5),
            "ew": profile.get("ew", 5)
        },
        "real_search"
    )

# =====================================
# 14. 화장품 분석
# =====================================

elif menu == "화장품 분석":

    st.header("🔬 화장품 성분 분석")

    category = st.selectbox(
        "화장품 종류",
        ["전체"] + categories
    )

    options = [
        name for name, product in products.items()
        if category == "전체"
        or product["type"] == category
    ]

    name = st.selectbox(
        "화장품 선택",
        sorted(options)
    )

    show_product(
        name,
        "analysis_favorite"
    )

# =====================================
# 15. 성분 사전
# =====================================

elif menu == "성분 검색":

    st.header("📖 화장품 성분 사전")

    keyword = st.text_input(
        "궁금한 성분명을 입력하세요."
    )

    function = st.selectbox(
        "성분 기능",
        ["전체"] + sorted({
            x[0]
            for x in ingredients.values()
        })
    )

    rows = []

    for name, data in ingredients.items():

        category, description = data

        if normalize(keyword) not in name:
            continue

        if function != "전체" and category != function:
            continue

        rows.append({
            "성분명": name,
            "주요 기능": category,
            "설명": description,
            "환경적 특성": environment.get(
                name,
                ("정보 부족", "")
            )[0]
        })

    st.write(f"검색 결과: {len(rows)}개")

    if rows:

        st.dataframe(
            pd.DataFrame(rows),
            hide_index=True,
            use_container_width=True
        )

    else:

        st.warning("검색 결과가 없습니다.")

# =====================================
# 16. 제품 비교
# =====================================

elif menu == "제품 비교":

    st.header("⚖️ 화장품 비교 분석")

    options = sorted(products.keys())

    col1, col2 = st.columns(2)

    with col1:

        name1 = st.selectbox(
            "첫 번째 제품",
            options
        )

    with col2:

        name2 = st.selectbox(
            "두 번째 제품",
            options,
            index=1
        )

    product1 = products[name1]
    product2 = products[name2]

    set1 = set(product1["ingredients"])
    set2 = set(product2["ingredients"])

    st.subheader("공통 성분")

    st.write(
        ", ".join(sorted(set1 & set2))
        or "확인된 공통 성분 없음"
    )

    st.caption(
        "등록된 성분 목록 기준이며 "
        "미등록 성분은 비교할 수 없습니다."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            "**첫 번째 제품에만 등록된 성분:**",
            ", ".join(sorted(set1 - set2))
            or "없음"
        )

        show_product(
            name1,
            "compare1_favorite"
        )

    with col2:

        st.write(
            "**두 번째 제품에만 등록된 성분:**",
            ", ".join(sorted(set2 - set1))
            or "없음"
        )

        show_product(
            name2,
            "compare2_favorite"
        )

# =====================================
# 17. 직접 성분 분석 및 데이터 등록
# =====================================

elif menu == "직접 성분 분석":

    st.header("📝 직접 화장품 성분 분석")

    st.caption(
        "제품 라벨에 표시된 정보를 입력하세요."
    )

    with st.form("direct_analysis"):

        registered = st.selectbox(
            "기존 실제 제품 선택",
            ["직접 입력"] + sorted(
                real_products.keys()
            )
        )

        name = st.text_input(
            "직접 입력할 제품명"
        )

        raw = st.text_area(
            "화장품 전성분",
            placeholder="글리세린, 판테놀, 세라마이드",
            height=180
        )

        price = st.number_input(
            "확인한 제품 가격 (0은 미입력)",
            min_value=0,
            step=1000
        )

        complete = st.checkbox(
            "제품 라벨의 전성분을 모두 입력했습니다."
        )

        submitted = st.form_submit_button(
            "성분 분석 및 저장"
        )

    if submitted:

        selected = parse_ingredients(raw)

        if selected:

            title = (
                registered
                if registered != "직접 입력"
                else name or "사용자 입력 화장품"
            )

            info = {
                "ingredients": selected,
                "price": price or None,
                "complete": complete
            }

            if registered != "직접 입력":

                st.session_state.user_data[
                    registered
                ] = info

                real_products[registered].update(info)

            product = make_product(
                "사용자 입력",
                [],
                selected,
                price or None,
                real=True,
                complete=complete
            )

            st.session_state.direct_result = (
                title,
                product
            )

        else:

            st.warning("성분을 입력해주세요.")

    if st.session_state.direct_result:

        title, product = (
            st.session_state.direct_result
        )

        st.subheader(title)

        analyze(product)

        eco_analysis(product)

        rows = []

        for x in product["ingredients"]:

            rows.append({
                "성분명": x,
                "기능": ingredients.get(
                    normalize(x),
                    ("미등록", "")
                )[0],
                "환경 정보": environment.get(
                    normalize(x),
                    ("미확인", "")
                )[0]
            })

        csv = pd.DataFrame(rows).to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "분석 결과 CSV 다운로드",
            data=csv,
            file_name="cosmetic_analysis.csv",
            mime="text/csv"
        )

# =====================================
# 18. 개인별 주의 성분 필터링
# =====================================

elif menu == "개인별 주의 성분":

    st.header("🛡️ 개인별 주의 성분")

    if not avoid_list:

        st.info(
            "왼쪽 사이드바에서 주의 성분을 선택하세요."
        )

    else:

        st.write(
            "**등록한 주의 성분:**",
            ", ".join(avoid_list)
        )

        rows = []

        for name, product in products.items():

            found = find_avoid(
                product["ingredients"],
                avoid_list
            )

            if found:

                result = "일치 성분명 있음"

            elif product["real"]:

                result = "전성분 확인 필요"

            else:

                result = "가상 목록에서 일치 없음"

            rows.append({
                "제품명": name,
                "제품 구분": product_label(product),
                "결과": result,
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
            "안전하다는 의미가 아닙니다."
        )

# =====================================
# 19. 환경 영향 분석
# =====================================

elif menu == "환경 영향 분석":

    st.header("🌍 화장품 환경 영향 탐구")

    name = st.selectbox(
        "제품 선택",
        sorted(products.keys())
    )

    product = products[name]

    eco_analysis(product)

    st.divider()

    st.subheader("지속가능한 화장품 소비 방법")

    st.write("• 필요한 양만 구매하고 사용하기")
    st.write("• 원료 공급망과 환경 인증 확인하기")
    st.write("• 지역별 분리배출 기준에 맞게 용기 배출하기")
    st.write("• 남은 화장품을 하수구에 대량 배출하지 않기")

# =====================================
# 20. 관심 제품
# =====================================

elif menu == "관심 제품":

    st.header("⭐ 나의 관심 제품")

    if not st.session_state.favorites:

        st.info("저장된 관심 제품이 없습니다.")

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
        "관심 제품 및 직접 입력한 정보는 "
        "현재 접속 세션에서만 유지됩니다."
    )

# =====================================
# 21. 참고 자료 및 하단 정보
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
        "위 사이트는 추가 검증 참고 자료이며 "
        "현재 앱과 실시간 연동되어 있지 않습니다."
    )

    st.write(
        "가상 제품의 가격과 환경 속성은 시연용입니다. "
        "실제 제품 후보의 판매 여부, 기능, 성분, 가격 및 "
        "홈페이지 주소는 공식 자료로 확인해야 합니다."
    )

    st.write(
        "이 웹앱은 화장품 성분과 지속가능한 소비에 대한 "
        "교육용 정보 제공을 목적으로 합니다."
    )

st.caption(
    "COSMETIC LAB | Sustainable Beauty & Chemistry"
)
