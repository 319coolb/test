
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="COSMETIC LAB",
    page_icon="🧴",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #fff5f8;
    color: #333333;
}
h1, h2, h3 {
    color: #b84b79;
}
.stButton > button {
    background-color: #e58eae;
    color: white;
    border-radius: 12px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# 성분 데이터베이스
ingredients = {
    "글리세린": ("보습", "피부의 수분 유지에 도움"),
    "히알루론산": ("보습", "수분을 끌어당겨 피부 보습에 도움"),
    "세라마이드": ("장벽 보호", "피부 장벽 유지에 도움"),
    "판테놀": ("진정", "피부 진정 및 보습에 도움"),
    "나이아신아마이드": ("미백", "피부 색소 침착 완화에 도움"),
    "병풀추출물": ("진정", "피부 진정에 도움"),
    "마데카소사이드": ("진정", "민감해진 피부 진정에 도움"),
    "알란토인": ("진정", "피부 보호 및 진정에 도움"),
    "살리실산": ("각질 관리", "각질 관리에 도움. 자극 가능성 있음"),
    "스쿠알란": ("보습", "피부 수분 손실 방지에 도움"),
    "베타인": ("보습", "피부 수분 유지에 도움"),
    "향료": ("향 부여", "민감한 피부에서 자극 가능성 있음"),
    "에탄올": ("용매", "일부 피부에서 건조함이나 자극 가능성 있음"),
    "토코페롤": ("항산화", "산화로부터 피부를 보호하는 데 도움")
}

# 가상 화장품 데이터베이스
products = {
    "히알루론 수분 크림": [
        "히알루론산", "글리세린", "세라마이드", "스쿠알란"
    ],
    "시카 진정 세럼": [
        "병풀추출물", "마데카소사이드", "판테놀", "알란토인"
    ],
    "브라이트닝 앰플": [
        "나이아신아마이드", "글리세린", "토코페롤"
    ],
    "약산성 보습 토너": [
        "베타인", "글리세린", "판테놀"
    ],
    "각질 케어 토너": [
        "살리실산", "글리세린", "에탄올"
    ],
    "세라마이드 장벽 크림": [
        "세라마이드", "판테놀", "스쿠알란", "글리세린"
    ],
    "데일리 모이스처 로션": [
        "글리세린", "베타인", "향료", "토코페롤"
    ],
    "수분 진정 앰플": [
        "히알루론산", "병풀추출물", "알란토인"
    ]
}

st.title("🧴 COSMETIC LAB")
st.write("내가 사용하는 화장품에는 어떤 성분이 들어 있을까?")
st.caption("화장품 성분을 쉽고 정확하게 이해하는 성분 탐구 플랫폼")

menu = st.sidebar.radio(
    "메뉴 선택",
    ["화장품 분석", "성분 검색", "제품 비교", "직접 성분 분석"]
)

st.sidebar.info(
    "현재 등록된 제품은 프로그램 시연을 위한 가상 제품입니다."
)

def analyze(product_ingredients):
    rows = []

    for name in product_ingredients:
        category, description = ingredients.get(
            name, ("정보 없음", "등록되지 않은 성분입니다.")
        )
        rows.append({
            "성분명": name,
            "주요 기능": category,
            "성분 설명": description
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

    caution = [
        x for x in product_ingredients
        if x in ["향료", "에탄올", "살리실산"]
    ]

    if caution:
        st.warning(
            "개인에 따라 자극이 발생할 수 있는 성분: "
            + ", ".join(caution)
        )
    else:
        st.info("등록된 주요 주의 성분은 확인되지 않았습니다.")

    st.caption(
        "실제 피부 반응은 성분의 농도, 배합 및 개인차에 따라 달라집니다."
    )

# 1. 화장품 분석
if menu == "화장품 분석":

    st.header("🔬 화장품 성분 분석")

    product = st.selectbox(
        "분석할 화장품을 선택하세요.",
        list(products.keys())
    )

    if st.button("성분 분석 시작"):
        selected = products[product]

        st.subheader(product)

        col1, col2, col3 = st.columns(3)

        col1.metric("등록 성분", len(selected))
        col2.metric(
            "보습 성분",
            sum(ingredients[x][0] == "보습" for x in selected)
        )
        col3.metric(
            "진정 성분",
            sum(ingredients[x][0] == "진정" for x in selected)
        )

        analyze(selected)

# 2. 성분 검색
elif menu == "성분 검색":

    st.header("🔎 화장품 성분 사전")

    keyword = st.text_input("궁금한 성분명을 입력하세요.")

    if keyword:
        results = [
            name for name in ingredients
            if keyword.lower() in name.lower()
        ]

        if results:
            for name in results:
                category, description = ingredients[name]

                with st.expander(name, expanded=True):
                    st.write("주요 기능:", category)
                    st.write("성분 설명:", description)
        else:
            st.warning("등록되지 않은 성분입니다.")
    else:
        analyze(list(ingredients.keys()))

# 3. 제품 비교
elif menu == "제품 비교":

    st.header("⚖️ 화장품 비교 분석")

    col1, col2 = st.columns(2)

    with col1:
        product1 = st.selectbox(
            "첫 번째 제품", list(products.keys())
        )

    with col2:
        product2 = st.selectbox(
            "두 번째 제품", list(products.keys()), index=1
        )

    if st.button("제품 비교하기"):

        set1 = set(products[product1])
        set2 = set(products[product2])

        st.subheader("공통 성분")
        st.write(", ".join(sorted(set1 & set2)) or "없음")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader(product1)
            st.write("차별 성분")
            st.write(", ".join(sorted(set1 - set2)) or "없음")
            analyze(products[product1])

        with col2:
            st.subheader(product2)
            st.write("차별 성분")
            st.write(", ".join(sorted(set2 - set1)) or "없음")
            analyze(products[product2])

# 4. 직접 성분 분석
elif menu == "직접 성분 분석":

    st.header("📝 나만의 화장품 성분 분석")

    product_name = st.text_input("화장품 이름")

    raw = st.text_area(
        "화장품 전성분을 쉼표로 구분하여 입력하세요.",
        placeholder="글리세린, 판테놀, 세라마이드",
        height=150
    )

    if st.button("입력한 성분 분석하기"):

        selected = [
            x.strip()
            for x in raw.replace("\n", ",").split(",")
            if x.strip()
        ]

        if selected:
            st.subheader(product_name or "사용자 등록 화장품")
            analyze(selected)
        else:
            st.warning("성분을 입력해주세요.")

st.divider()
st.caption(
    "COSMETIC LAB | 화장품 성분 탐구 프로젝트 "
    "| 교육 및 정보 제공 목적"
)
