
import streamlit as st
import pandas as pd

# =====================================
# 페이지 및 디자인 설정
# =====================================

st.set_page_config(
    page_title="COSMETIC LAB",
    page_icon="🌿",
    layout="wide"
)


st.markdown("""
<style>
/* 전체 배경 */
.stApp {
    background-color: #f4faf6 !important;
}

/* 일반 글씨 */
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #263b32 !important;
}

/* 제목 */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #34785b !important;
}

/* 사이드바 */
[data-testid="stSidebar"] {
    background-color: #e3f1e8 !important;
}

/* 입력창 */
.stApp input,
.stApp textarea {
    background-color: #ffffff !important;
    color: #263b32 !important;
}

/* 선택창 */
[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #263b32 !important;
}

/* 버튼 */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #4c9875 !important;
    border-radius: 12px;
    border: none;
}

.stButton > button p,
.stFormSubmitButton > button p {
    color: #ffffff !important;
}

/* 수치 표시 카드 */
[data-testid="stMetric"] {
    background-color: #e5f3e9 !important;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #263b32 !important;
}

/* 펼치기 메뉴 */
[data-testid="stExpander"] {
    background-color: #ffffff !important;
}

/* 상단 메뉴 */
[data-testid="stHeader"] {
    background-color: #f4faf6 !important;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# 성분 데이터베이스
# =====================================

ingredients = {
    "글리세린": ("보습", "피부의 수분 유지에 도움"),
    "히알루론산": ("보습", "수분을 끌어당겨 보습에 도움"),
    "세라마이드": ("피부 장벽 보호", "피부 장벽 유지에 도움"),
    "판테놀": ("진정", "피부 진정 및 보습에 도움"),
    "나이아신아마이드": ("미백", "색소 침착 완화에 도움"),
    "병풀추출물": ("진정", "피부 진정에 도움"),
    "마데카소사이드": ("진정", "피부 진정에 도움"),
    "알란토인": ("진정", "피부 보호 및 진정에 도움"),
    "살리실산": ("각질 관리", "각질 관리에 도움"),
    "스쿠알란": ("보습", "피부 수분 손실 방지에 도움"),
    "베타인": ("보습", "피부 수분 유지에 도움"),
    "향료": ("향 부여", "제품에 향을 부여"),
    "에탄올": ("용매", "다른 성분을 녹이는 용매"),
    "토코페롤": ("항산화", "산화 방지에 도움"),
    "디메티콘": ("피부 보호", "피부 표면에 보호막 형성"),
    "폴리에틸렌": ("제형 조절", "제품의 질감 조절"),
    "옥시벤존": ("자외선 차단", "자외선 흡수"),
    "옥티녹세이트": ("자외선 차단", "자외선 흡수")
}

# =====================================
# 환경 정보 데이터베이스
# =====================================

environment = {
    "글리세린": (
        "생분해성",
        "일반적으로 생분해가 가능한 물질입니다."
    ),
    "히알루론산": (
        "생분해성",
        "생물학적 분해가 가능한 고분자입니다."
    ),
    "에탄올": (
        "생분해성",
        "생분해가 가능하지만 배출량에 따라 환경 영향이 달라집니다."
    ),
    "베타인": (
        "생분해성",
        "일반적으로 생분해가 가능한 물질입니다."
    ),
    "스쿠알란": (
        "원료 공급망",
        "원료의 유래와 생산 방식에 따라 환경 영향이 달라집니다."
    ),
    "병풀추출물": (
        "원료 공급망",
        "재배 및 추출 과정의 환경 영향을 고려해야 합니다."
    ),
    "향료": (
        "추가 확인 필요",
        "개별 구성 성분의 환경 정보가 필요합니다."
    ),
    "살리실산": (
        "수생 환경 고려",
        "배출 농도와 노출 조건에 따른 영향을 고려해야 합니다."
    ),
    "디메티콘": (
        "환경 잔류 고려",
        "환경 중 거동과 분해 특성을 고려해야 합니다."
    ),
    "폴리에틸렌": (
        "환경 잔류 고려",
        "고체 미세플라스틱 입자 형태라면 환경 잔류 문제가 발생할 수 있습니다."
    ),
    "옥시벤존": (
        "수생 환경 고려",
        "수생 생물에 대한 영향이 연구되고 있으며 일부 지역에서 사용이 제한됩니다."
    ),
    "옥티녹세이트": (
        "수생 환경 고려",
        "수생 생태계 영향이 연구되고 있습니다."
    )
}

# =====================================
# 가상 화장품 데이터베이스
# 가격과 환경 속성도 시연용 가상 정보
# =====================================

products = {
    "히알루론 수분 크림": {
        "type": "크림",
        "price": 18000,
        "ingredients": [
            "히알루론산", "글리세린",
            "세라마이드", "스쿠알란"
        ],
        "functions": ["보습", "피부 장벽 보호"],
        "eco": ["재활용 가능한 포장"]
    },
    "시카 진정 세럼": {
        "type": "세럼",
        "price": 22000,
        "ingredients": [
            "병풀추출물", "마데카소사이드",
            "판테놀", "알란토인"
        ],
        "functions": ["진정", "보습"],
        "eco": ["재활용 가능한 포장"]
    },
    "브라이트닝 앰플": {
        "type": "앰플",
        "price": 28000,
        "ingredients": [
            "나이아신아마이드",
            "글리세린", "토코페롤"
        ],
        "functions": ["미백", "보습", "항산화"],
        "eco": []
    },
    "약산성 보습 토너": {
        "type": "토너",
        "price": 9500,
        "ingredients": [
            "베타인", "글리세린", "판테놀"
        ],
        "functions": ["보습", "진정"],
        "eco": ["재활용 가능한 포장"]
    },
    "각질 케어 토너": {
        "type": "토너",
        "price": 15000,
        "ingredients": [
            "살리실산", "글리세린", "에탄올"
        ],
        "functions": ["각질 관리"],
        "eco": []
    },
    "세라마이드 장벽 크림": {
        "type": "크림",
        "price": 32000,
        "ingredients": [
            "세라마이드", "판테놀",
            "스쿠알란", "글리세린"
        ],
        "functions": ["피부 장벽 보호", "보습", "진정"],
        "eco": ["재활용 가능한 포장"]
    },
    "데일리 모이스처 로션": {
        "type": "로션",
        "price": 12000,
        "ingredients": [
            "글리세린", "베타인",
            "향료", "토코페롤", "디메티콘"
        ],
        "functions": ["보습", "항산화"],
        "eco": []
    },
    "수분 진정 앰플": {
        "type": "앰플",
        "price": 19000,
        "ingredients": [
            "히알루론산", "병풀추출물", "알란토인"
        ],
        "functions": ["보습", "진정"],
        "eco": ["재활용 가능한 포장"]
    },
    "데일리 선크림": {
        "type": "선크림",
        "price": 25000,
        "ingredients": [
            "옥시벤존", "옥티녹세이트",
            "글리세린", "디메티콘"
        ],
        "functions": ["자외선 차단", "보습"],
        "eco": []
    },
    "스크럽 클렌저": {
        "type": "클렌저",
        "price": 8000,
        "ingredients": [
            "폴리에틸렌", "글리세린", "향료"
        ],
        "functions": ["각질 관리"],
        "eco": []
    }
}

# =====================================
# 세션 상태 초기화
# =====================================

if "profile" not in st.session_state:
    st.session_state.profile = None

if "favorites" not in st.session_state:
    st.session_state.favorites = []

if "avoid" not in st.session_state:
    st.session_state.avoid = []

# =====================================
# 사이드바
# =====================================

st.sidebar.title("🌿 COSMETIC LAB")

menu = st.sidebar.radio(
    "메뉴 선택",
    [
        "홈",
        "맞춤형 화장품 찾기",
        "화장품 분석",
        "성분 검색",
        "제품 비교",
        "직접 성분 분석",
        "개인별 주의 성분",
        "환경 영향 분석",
        "관심 제품"
    ]
)

st.sidebar.divider()

st.sidebar.multiselect(
    "피하고 싶은 성분",
    sorted(ingredients.keys()),
    key="avoid"
)

custom_avoid = st.sidebar.text_input(
    "기타 주의 성분",
    placeholder="쉼표로 구분"
)

avoid_list = set(st.session_state.avoid)

avoid_list.update(
    x.strip()
    for x in custom_avoid.split(",")
    if x.strip()
)

st.sidebar.info(
    "모든 제품명, 가격 및 제품별 환경 속성은 "
    "교육용 가상 데이터입니다."
)

# =====================================
# 공통 함수
# =====================================

def find_avoid(selected, extra=None):

    targets = set(avoid_list)

    if extra:
        targets.update(extra)

    targets = {
        x.strip().casefold()
        for x in targets
    }

    return [
        x for x in selected
        if x.strip().casefold() in targets
    ]


def personal_check(selected):

    st.subheader("🛡️ 개인별 주의 성분")

    matches = find_avoid(selected)

    if not avoid_list:
        st.info("사이드바에서 주의 성분을 설정하세요.")

    elif matches:
        st.warning(
            "등록한 주의 성분 포함: "
            + ", ".join(matches)
        )

    else:
        st.success(
            "등록한 주의 성분과 일치하는 이름이 "
            "발견되지 않았습니다."
        )

    st.caption(
        "성분명 별칭이나 복합 원료는 자동으로 "
        "구분하지 못할 수 있습니다. "
        "알레르기 안전성을 보장하지 않습니다."
    )


def analyze(selected):

    rows = []

    for name in selected:

        category, description = ingredients.get(
            name,
            ("정보 없음", "등록되지 않은 성분입니다.")
        )

        rows.append({
            "성분명": name,
            "주요 기능": category,
            "설명": description
        })

    st.dataframe(
        pd.DataFrame(rows),
        hide_index=True,
        use_container_width=True
    )

    caution = [
        x for x in selected
        if x in ["향료", "에탄올", "살리실산"]
    ]

    if caution:
        st.warning(
            "개인에 따라 자극이 발생할 수 있는 성분: "
            + ", ".join(caution)
        )

    personal_check(selected)

    st.caption(
        "실제 피부 반응은 성분의 농도, 배합, "
        "사용 방법 및 개인차에 따라 달라집니다."
    )


def eco_analysis(selected):

    st.subheader("🌍 환경 영향 분석")

    rows = []

    for name in selected:

        category, description = environment.get(
            name,
            ("정보 부족", "등록된 환경 정보가 없습니다.")
        )

        rows.append({
            "성분명": name,
            "환경적 특성": category,
            "상세 설명": description
        })

    df = pd.DataFrame(rows)

    known = sum(
        x in environment for x in selected
    )

    caution = sum(
        environment.get(x, ("", ""))[0]
        in ["수생 환경 고려", "환경 잔류 고려"]
        for x in selected
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("등록 성분", len(selected))
    col2.metric("환경 정보 보유", known)
    col3.metric("환경 검토 대상", caution)

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )

    if not df.empty:
        st.bar_chart(
            df["환경적 특성"].value_counts()
        )

    st.info(
        "환경 영향은 성분의 농도, 형태, 생산 과정, "
        "사용량 및 폐기 방식에 따라 달라집니다. "
        "제품 전체의 친환경성을 판정하는 결과가 아닙니다."
    )


def favorite_button(name, key):

    saved = name in st.session_state.favorites

    label = "관심 제품 해제" if saved else "관심 제품 저장"

    if st.button(label, key=key):

        if saved:
            st.session_state.favorites.remove(name)
        else:
            st.session_state.favorites.append(name)

        st.rerun()


def price_match(price, budget):

    if budget == "제한 없음":
        return True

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

    selected = product["ingredients"]

    if preference == "생분해성 성분 정보":

        return any(
            environment.get(x, ("", ""))[0] == "생분해성"
            for x in selected
        )

    if preference == "수생 환경 검토 성분 제외":

        return not any(
            environment.get(x, ("", ""))[0]
            == "수생 환경 고려"
            for x in selected
        )

    if preference == "폴리에틸렌 제외":

        return "폴리에틸렌" not in selected

    return preference in product["eco"]


def skin_information(skin):

    tips = {
        "건성": "보습 및 피부 장벽 보호 관련 정보를 참고할 수 있습니다.",
        "지성": "제품의 제형과 사용 후 피부 반응을 함께 확인하세요.",
        "복합성": "부위별 피부 특성과 제품 사용감을 함께 고려하세요.",
        "민감성": "알려진 알레르기 성분과 개인별 자극 경험을 확인하세요.",
        "모르겠음": "피부 유형을 몰라도 원하는 기능을 기준으로 검색할 수 있습니다."
    }

    return tips[skin]


# =====================================
# 1. 홈 화면
# =====================================

if menu == "홈":

    st.title("🌿 COSMETIC LAB")
    st.subheader("나의 피부부터 지구의 환경까지")

    st.write(
        "화장품 성분의 기능과 환경적 특성을 분석하고 "
        "사용자의 소비 기준에 맞는 제품을 탐색하는 플랫폼입니다."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("등록 제품", len(products))
    col2.metric("등록 성분", len(ingredients))
    col3.metric("환경 정보", len(environment))

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("👤 맞춤형 화장품 찾기")

        st.write(
            "피부 유형, 원하는 기능, 주의 성분, "
            "환경적 가치 및 가격대를 설정할 수 있습니다."
        )

        st.subheader("🔬 성분 분석")

        st.write(
            "화장품의 성분별 기능과 특성을 확인합니다."
        )

    with col2:

        st.subheader("🌎 환경 영향 분석")

        st.write(
            "생분해성, 환경 잔류 및 수생 생태계 "
            "관련 정보를 확인합니다."
        )

        st.subheader("⚖️ 제품 비교")

        st.write(
            "여러 화장품의 공통 성분과 차별 성분을 비교합니다."
        )

    st.info(
        "왼쪽 메뉴에서 맞춤형 화장품 찾기를 선택하여 "
        "설문을 시작하세요."
    )

# =====================================
# 2. 사용자 맞춤형 설문 및 필터링
# =====================================

elif menu == "맞춤형 화장품 찾기":

    st.title("👤 나만의 화장품 찾기")

    st.write(
        "자신의 소비 기준을 설정하고 "
        "조건에 맞는 제품을 탐색하세요."
    )

    old = st.session_state.profile or {}

    with st.form("personal_survey"):

        st.subheader("STEP 1. 피부 유형")

        skin_options = [
            "건성", "지성", "복합성",
            "민감성", "모르겠음"
        ]

        skin = st.radio(
            "자신의 피부 유형을 선택하세요.",
            skin_options,
            index=skin_options.index(
                old.get("skin", "모르겠음")
            )
        )

        st.divider()

        st.subheader("STEP 2. 원하는 화장품 기능")

        functions = st.multiselect(
            "중요하게 생각하는 기능을 선택하세요.",
            [
                "보습", "진정", "피부 장벽 보호",
                "각질 관리", "미백", "항산화",
                "자외선 차단"
            ],
            default=old.get("functions", [])
        )

        product_type = st.selectbox(
            "원하는 화장품 종류",
            [
                "전체", "토너", "세럼", "앰플",
                "크림", "로션", "선크림", "클렌저"
            ]
        )

        st.divider()

        st.subheader("STEP 3. 개인별 주의 성분")

        survey_avoid = st.multiselect(
            "피하고 싶은 성분을 선택하세요.",
            sorted(ingredients.keys()),
            default=old.get("avoid", [])
        )

        st.caption(
            "사이드바에서 설정한 주의 성분도 함께 적용됩니다."
        )

        st.divider()

        st.subheader("STEP 4. 환경적 가치")

        eco_preferences = st.multiselect(
            "중요하게 생각하는 환경 조건을 선택하세요.",
            [
                "생분해성 성분 정보",
                "수생 환경 검토 성분 제외",
                "폴리에틸렌 제외",
                "재활용 가능한 포장",
                "동물복지 관련 인증"
            ],
            default=old.get("eco", [])
        )

        st.caption(
            "등록된 성분 및 가상 제품 정보에 한해 비교합니다."
        )

        st.divider()

        st.subheader("STEP 5. 희망 가격대")

        budget = st.radio(
            "구매 희망 가격대를 선택하세요.",
            [
                "1만 원 미만",
                "1만~2만 원 미만",
                "2만~3만 원 미만",
                "3만 원 이상",
                "제한 없음"
            ],
            index=4
        )

        st.divider()

        st.subheader("STEP 6. 소비 가치 우선순위")

        function_weight = st.slider(
            "원하는 기능의 중요도",
            0, 10, 5
        )

        eco_weight = st.slider(
            "환경적 가치의 중요도",
            0, 10, 5
        )

        strict_eco = st.checkbox(
            "선택한 환경 조건을 모두 충족하는 제품만 표시"
        )

        submitted = st.form_submit_button(
            "맞춤형 제품 분석 시작",
            use_container_width=True
        )

    if submitted:

        st.session_state.profile = {
            "skin": skin,
            "functions": functions,
            "type": product_type,
            "avoid": survey_avoid,
            "eco": eco_preferences,
            "budget": budget,
            "function_weight": function_weight,
            "eco_weight": eco_weight,
            "strict_eco": strict_eco
        }

    profile = st.session_state.profile

    if profile:

        st.divider()

        st.header("📊 맞춤형 분석 결과")

        st.write(
            "**선택한 피부 유형:**",
            profile["skin"]
        )

        st.info(
            skin_information(profile["skin"])
        )

        st.caption(
            "피부 유형은 참고 정보 제공에 사용되며 "
            "제품의 안전성이나 피부 적합성을 "
            "자동으로 판정하지 않습니다."
        )

        results = []

        for name, product in products.items():

            selected = product["ingredients"]

            # 제품 종류 필터
            if (
                profile["type"] != "전체"
                and product["type"] != profile["type"]
            ):
                continue

            # 가격 필터
            if not price_match(
                product["price"],
                profile["budget"]
            ):
                continue

            # 주의 성분 필터
            if find_avoid(
                selected,
                profile["avoid"]
            ):
                continue

            # 기능 일치 여부
            matched_functions = [
                x for x in profile["functions"]
                if x in product["functions"]
            ]

            # 환경 조건 일치 여부
            matched_eco = [
                x for x in profile["eco"]
                if eco_match(product, x)
            ]

            if profile["strict_eco"]:
                if len(matched_eco) != len(profile["eco"]):
                    continue

            # 사용자 조건 일치율 계산
            numerator = 0
            denominator = 0

            if profile["functions"]:

                numerator += (
                    len(matched_functions)
                    * profile["function_weight"]
                )

                denominator += (
                    len(profile["functions"])
                    * profile["function_weight"]
                )

            if profile["eco"]:

                numerator += (
                    len(matched_eco)
                    * profile["eco_weight"]
                )

                denominator += (
                    len(profile["eco"])
                    * profile["eco_weight"]
                )

            score = (
                round(numerator / denominator * 100)
                if denominator > 0 else None
            )

            results.append({
                "name": name,
                "product": product,
                "score": score,
                "functions": matched_functions,
                "eco": matched_eco
            })

        results.sort(
            key=lambda x: (
                -(x["score"] if x["score"] is not None else 0),
                x["product"]["price"]
            )
        )

        st.metric(
            "필터링된 제품",
            f"{len(results)}개"
        )

        if not results:

            st.warning(
                "현재 모든 필수 조건을 만족하는 "
                "등록 제품이 없습니다. "
                "가격대 또는 검색 조건을 조정해보세요."
            )

        else:

            st.caption(
                "조건 일치율은 선택한 기능 및 환경 조건의 "
                "일치 정도입니다. 제품의 효능, 안전성 또는 "
                "친환경성 점수가 아닙니다."
            )

            for i, result in enumerate(results):

                product = result["product"]
                name = result["name"]

                with st.container(border=True):

                    col1, col2 = st.columns([3, 1])

                    with col1:

                        st.subheader(name)

                        st.write(
                            f'{product["type"]} | '
                            f'{product["price"]:,}원'
                        )

                        st.write(
                            "**일치하는 기능:**",
                            ", ".join(result["functions"])
                            or "선택한 기능과 일치 없음"
                        )

                        st.write(
                            "**일치하는 환경 조건:**",
                            ", ".join(result["eco"])
                            or "확인된 일치 조건 없음"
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

                        else:
                            st.write("일치율 산정 조건 없음")

                    unmatched_eco = [
                        x for x in profile["eco"]
                        if x not in result["eco"]
                    ]

                    if unmatched_eco:
                        st.caption(
                            "미충족 또는 미확인 환경 조건: "
                            + ", ".join(unmatched_eco)
                        )

                    favorite_button(
                        name,
                        f"survey_fav_{i}"
                    )

                    with st.expander("상세 성분 분석"):

                        analyze(product["ingredients"])

                    with st.expander("환경 영향 분석"):

                        eco_analysis(product["ingredients"])

# =====================================
# 3. 화장품 분석
# =====================================

elif menu == "화장품 분석":

    st.title("🔬 화장품 성분 분석")

    category = st.selectbox(
        "화장품 종류",
        [
            "전체", "토너", "세럼", "앰플",
            "크림", "로션", "선크림", "클렌저"
        ]
    )

    options = [
        name for name, product in products.items()
        if category == "전체"
        or product["type"] == category
    ]

    name = st.selectbox(
        "화장품 선택",
        options
    )

    product = products[name]

    st.subheader(name)

    st.write(
        f'가격: {product["price"]:,}원'
    )

    st.write(
        "주요 기능:",
        ", ".join(product["functions"])
    )

    favorite_button(name, "analysis_fav")

    selected = product["ingredients"]

    col1, col2, col3 = st.columns(3)

    col1.metric("등록 성분", len(selected))

    col2.metric(
        "보습 성분",
        sum(
            ingredients[x][0] == "보습"
            for x in selected
        )
    )

    col3.metric(
        "진정 성분",
        sum(
            ingredients[x][0] == "진정"
            for x in selected
        )
    )

    tab1, tab2 = st.tabs(
        ["성분 및 주의사항", "환경 영향"]
    )

    with tab1:
        analyze(selected)

    with tab2:
        eco_analysis(selected)

# =====================================
# 4. 성분 검색
# =====================================

elif menu == "성분 검색":

    st.title("🔎 화장품 성분 사전")

    keyword = st.text_input(
        "검색할 성분명을 입력하세요."
    )

    category = st.selectbox(
        "성분 기능",
        ["전체"] + sorted({
            x[0] for x in ingredients.values()
        })
    )

    results = [
        name for name in ingredients
        if keyword.casefold() in name.casefold()
        and (
            category == "전체"
            or ingredients[name][0] == category
        )
    ]

    st.write(f"검색 결과: {len(results)}개")

    for name in results:

        function, description = ingredients[name]

        eco_category, eco_description = environment.get(
            name,
            ("정보 부족", "등록된 환경 정보가 없습니다.")
        )

        with st.expander(name):

            st.write("**주요 기능:**", function)
            st.write("**성분 설명:**", description)
            st.write("**환경적 특성:**", eco_category)
            st.write("**환경 설명:**", eco_description)

    if not results:
        st.warning("검색 결과가 없습니다.")

# =====================================
# 5. 제품 비교
# =====================================

elif menu == "제품 비교":

    st.title("⚖️ 화장품 비교 분석")

    col1, col2 = st.columns(2)

    with col1:

        name1 = st.selectbox(
            "첫 번째 제품",
            list(products.keys())
        )

    with col2:

        name2 = st.selectbox(
            "두 번째 제품",
            list(products.keys()),
            index=1
        )

    product1 = products[name1]
    product2 = products[name2]

    set1 = set(product1["ingredients"])
    set2 = set(product2["ingredients"])

    st.subheader("공통 성분")

    st.write(
        ", ".join(sorted(set1 & set2))
        or "없음"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(name1)

        st.metric(
            "가격",
            f'{product1["price"]:,}원'
        )

        st.write(
            "**차별 성분:**",
            ", ".join(sorted(set1 - set2))
            or "없음"
        )

        analyze(product1["ingredients"])
        eco_analysis(product1["ingredients"])

    with col2:

        st.subheader(name2)

        st.metric(
            "가격",
            f'{product2["price"]:,}원'
        )

        st.write(
            "**차별 성분:**",
            ", ".join(sorted(set2 - set1))
            or "없음"
        )

        analyze(product2["ingredients"])
        eco_analysis(product2["ingredients"])

# =====================================
# 6. 직접 성분 분석
# =====================================

elif menu == "직접 성분 분석":

    st.title("📝 직접 화장품 성분 분석")

    name = st.text_input("화장품 이름")

    raw = st.text_area(
        "화장품 전성분을 쉼표로 구분하여 입력하세요.",
        placeholder="글리세린, 판테놀, 향료",
        height=180
    )

    if st.button("성분 분석 시작"):

        selected = list(dict.fromkeys(
            x.strip()
            for x in raw.replace("\n", ",").split(",")
            if x.strip()
        ))

        if selected:

            st.subheader(
                name or "사용자 입력 화장품"
            )

            analyze(selected)
            eco_analysis(selected)

        else:
            st.warning("성분을 입력해주세요.")

# =====================================
# 7. 개인별 주의 성분 필터링
# =====================================

elif menu == "개인별 주의 성분":

    st.title("🛡️ 개인별 주의 성분 필터")

    if not avoid_list:

        st.info(
            "사이드바에서 피하고 싶은 성분을 설정하세요."
        )

    else:

        st.write(
            "**등록한 주의 성분:**",
            ", ".join(sorted(avoid_list))
        )

        matched = []
        unmatched = []

        for name, product in products.items():

            found = find_avoid(
                product["ingredients"]
            )

            if found:
                matched.append((name, found))
            else:
                unmatched.append(name)

        st.subheader("주의 성분이 확인된 제품")

        if matched:

            for name, found in matched:

                st.warning(
                    name + " : " + ", ".join(found)
                )

        else:
            st.write("해당 제품이 없습니다.")

        st.subheader("등록 성분과 일치하지 않는 제품")

        if unmatched:

            for name in unmatched:
                st.write("• " + name)

        else:
            st.write("해당 제품이 없습니다.")

        st.caption(
            "등록된 성분 목록만 비교한 결과이며 "
            "알레르기 안전성을 보장하지 않습니다."
        )

# =====================================
# 8. 환경 영향 분석
# =====================================

elif menu == "환경 영향 분석":

    st.title("🌍 환경 영향 분석")

    name = st.selectbox(
        "환경 영향을 분석할 제품",
        list(products.keys())
    )

    product = products[name]

    eco_analysis(product["ingredients"])

    st.subheader("제품별 환경 속성")

    st.write(
        ", ".join(product["eco"])
        or "등록된 환경 속성 없음"
    )

    st.caption(
        "제품별 환경 속성은 시연용 가상 데이터입니다."
    )

    st.divider()

    st.subheader("지속가능한 화장품 소비 방법")

    st.write("• 필요한 양만 구매하고 사용하기")
    st.write("• 원료 공급망과 환경 인증 확인하기")
    st.write("• 지역별 분리배출 기준에 맞게 용기 배출하기")
    st.write("• 남은 화장품을 하수구에 대량 배출하지 않기")

# =====================================
# 9. 관심 제품 저장
# =====================================

elif menu == "관심 제품":

    st.title("⭐ 나의 관심 제품")

    if not st.session_state.favorites:

        st.info(
            "아직 저장한 관심 제품이 없습니다."
        )

    else:

        for i, name in enumerate(
            list(st.session_state.favorites)
        ):

            product = products[name]

            with st.container(border=True):

                st.subheader(name)

                st.write(
                    f'{product["price"]:,}원'
                )

                st.write(
                    "주요 기능:",
                    ", ".join(product["functions"])
                )

                favorite_button(
                    name,
                    f"saved_{i}"
                )

                with st.expander("성분 확인"):

                    analyze(product["ingredients"])

    st.caption(
        "관심 제품은 현재 접속 세션 동안 저장됩니다."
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
        "[유럽화학물질청 ECHA]"
        "(https://echa.europa.eu/)"
    )

    st.markdown(
        "[PubChem 화학물질 데이터베이스]"
        "(https://pubchem.ncbi.nlm.nih.gov/)"
    )

    st.write(
        "위 사이트는 성분 정보의 추가 검증을 위한 "
        "참고 자료입니다. 현재 앱과 실시간으로 "
        "연동되어 있지 않습니다."
    )

    st.write(
        "등록된 제품, 가격, 환경 속성 및 일부 성분 설명은 "
        "교육용 시연을 위한 데이터입니다."
    )

st.caption(
    "COSMETIC LAB | Sustainable Beauty & Chemistry "
    "| 화학과 환경을 연결하는 소비 플랫폼"
)
