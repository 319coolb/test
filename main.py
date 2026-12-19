
import random
import streamlit as st

st.set_page_config(
    page_title="CHEMISTRY FACTORY",
    page_icon="🧪",
    layout="wide"
)

# =====================================
# 1. 성분 학습 데이터
# =====================================

CARDS = {
    "글리세린": "물을 끌어당기는 성질과 보습제의 역할",
    "히알루론산": "물과 결합하는 고분자와 수분 유지",
    "정제수": "수용성 물질을 녹이는 용매의 역할",
    "산화아연": "무기 자외선 차단 성분의 역할",
    "이산화티타늄": "백색 안료 및 무기 자외선 차단 성분",
    "산화철": "색을 표현하는 무기 안료",
    "유화제": "물과 기름이 섞인 상태를 안정화하는 역할",
    "분산제": "입자가 고르게 분산되도록 돕는 역할",
    "보존제": "미생물에 의한 제품 오염을 억제하는 역할",
    "점증제": "제품 점도와 질감을 조절하는 역할",
    "피막형성제": "표면에 막을 형성하는 고분자 등의 역할",
    "왁스": "고체 또는 반고체 제형과 관련된 물질",
    "식용 색소": "식품에 색을 부여하는 물질의 예",
    "탄산칼슘": "석회석의 주요 성분과 무기물의 예",
    "염화나트륨": "소금의 주요 성분과 이온 결합의 예"
}

# =====================================
# 2. 제품별 학습 미션
# =====================================

PRODUCTS = {
    "앰플": (
        "🧴",
        "수분 유지와 용매",
        ["글리세린", "히알루론산", "정제수"]
    ),

    "선크림": (
        "☀️",
        "무기 차단 성분과 피막",
        ["산화아연", "이산화티타늄", "피막형성제"]
    ),

    "파운데이션 / 쿠션": (
        "💄",
        "안료와 입자의 분산",
        ["산화철", "이산화티타늄", "분산제"]
    ),

    "토너": (
        "💧",
        "용매, 보습, 보존",
        ["정제수", "글리세린", "보존제"]
    ),

    "크림": (
        "🫙",
        "유화 현상과 제형",
        ["유화제", "점증제", "글리세린"]
    ),

    "립밤": (
        "💄",
        "고체 제형과 표면 보호막",
        ["왁스", "피막형성제", "점증제"]
    )
}

# =====================================
# 3. 제조 공정 학습 및 퀴즈
# =====================================

STAGES = [

    (
        "🧪",
        "원료 확인",
        "원료의 이름과 역할을 확인하는 단계입니다.",
        "원료를 알아볼 때 가장 중요한 것은?",
        [
            "성분명과 역할 확인",
            "용기의 색깔만 확인",
            "향만으로 판단"
        ],
        0,
        "성분명과 역할을 함께 이해하는 것이 중요합니다."
    ),

    (
        "⚗️",
        "배합 원리 탐구",
        "혼합물과 제형에 적용되는 화학 개념을 학습합니다.",
        "물과 기름의 혼합 상태를 안정화하는 역할은?",
        [
            "색소",
            "유화제",
            "향료"
        ],
        1,
        "유화제는 잘 섞이지 않는 물과 기름의 혼합 상태를 "
        "안정화하는 데 사용됩니다."
    ),

    (
        "🔬",
        "안정성 확인",
        "제품의 물리적 상태와 품질을 평가하는 원리를 배웁니다.",
        "제품이 균일해 보인다는 사실만으로 안전성을 확정할 수 있을까요?",
        [
            "항상 가능하다",
            "색이 예쁘면 가능하다",
            "확정할 수 없다"
        ],
        2,
        "제품의 안전성과 품질은 적절한 시험 및 검증이 필요합니다."
    ),

    (
        "📦",
        "품질 검사 및 표시",
        "소비자가 제품 정보를 이해하는 방법을 학습합니다.",
        "화장품의 성분 정보를 확인하려면 무엇을 봐야 할까요?",
        [
            "전성분 표시",
            "광고 모델",
            "포장 디자인만"
        ],
        0,
        "전성분 표시는 제품에 포함된 성분을 확인하는 데 도움이 됩니다."
    )
]

# =====================================
# 4. 게임 상태 관리
# =====================================

def new_game():

    st.session_state.factory = {
        "page": "home",
        "product": None,
        "choices": [],
        "selected": [],
        "ingredient_score": 0,
        "stage": 0,
        "answers": {},
        "checked": False
    }


if "factory" not in st.session_state:

    new_game()


g = st.session_state.factory


def start(name):

    new_game()

    game = st.session_state.factory

    game["product"] = name

    correct = PRODUCTS[name][2]

    others = [
        x for x in CARDS
        if x not in correct
    ]

    # 정답 카드와 다른 카드 무작위 배치

    game["choices"] = random.sample(
        correct + random.sample(others, 3),
        6
    )

    game["page"] = "ingredients"

    st.rerun()

# =====================================
# 5. 트럭 이동 애니메이션
# =====================================

def track(stage):

    completed = min(stage, 4)

    left = completed * 25

    old = max(0, completed - 1) * 25

    st.markdown(f"""
    <style>

    @keyframes factory-drive {{

        from {{
            left: {old}%;
        }}

        to {{
            left: {left}%;
        }}

    }}

    .factory-road {{
        height: 78px;
        position: relative;
        margin: 16px 35px 8px;
        border-bottom: 4px dashed #8595a4;
    }}

    .factory-truck {{
        position: absolute;
        left: {left}%;
        bottom: 7px;
        font-size: 40px;
        transform: translateX(-50%) scaleX(-1);
        animation: factory-drive 0.8s ease-out;
    }}

    </style>

    <div class="factory-road">

        <div class="factory-truck">
            🚚
        </div>

    </div>

    """, unsafe_allow_html=True)

    cols = st.columns(5)

    labels = [
        "원료",
        "배합 원리",
        "안정성",
        "품질 검사",
        "완성"
    ]

    for i, label in enumerate(labels):

        with cols[i]:

            if i < completed:

                st.success("✓ " + label)

            elif i == completed:

                st.info("📍 " + label)

            else:

                st.caption(label)

# =====================================
# 6. 공통 화면
# =====================================

st.title("🧪 CHEMISTRY FACTORY")

st.caption(
    "화학 개념을 탐구하는 가상 화장품 연구소"
)

st.sidebar.title("🏭 연구소")

if st.sidebar.button("처음으로 돌아가기"):

    new_game()

    st.rerun()

st.sidebar.info(
    "교육용 시뮬레이션이며 "
    "실제 화장품 제조법이 아닙니다."
)

st.divider()

# =====================================
# 7. 첫 번째 화면: 제품 선택
# =====================================

if g["page"] == "home":

    st.header("어떤 제품을 연구할까요?")

    st.write(
        "제품을 선택하고 성분 역할과 "
        "제조 공정에 관한 미션에 도전해 보세요."
    )

    product_names = list(PRODUCTS.keys())

    for i in range(0, len(PRODUCTS), 3):

        cols = st.columns(3)

        for col, name in zip(
            cols,
            product_names[i:i+3]
        ):

            with col:

                with st.container(border=True):

                    emoji, topic, correct = PRODUCTS[name]

                    st.title(emoji)

                    st.subheader(name)

                    st.caption(topic)

                    if st.button(
                        "연구 시작",
                        key="start_" + name,
                        use_container_width=True
                    ):

                        start(name)

# =====================================
# 8. 두 번째 화면: 성분 선택 게임
# =====================================

elif g["page"] == "ingredients":

    name = g["product"]

    emoji, topic, correct = PRODUCTS[name]

    st.header(
        f"{emoji} {name} 연구 미션"
    )

    st.write(
        f"**학습 주제: {topic}**"
    )

    st.info(
        "학습 주제와 가장 관련 있는 카드 3개를 "
        "선택하세요. 실제 화장품 배합표는 아닙니다."
    )

    for i in range(0, 6, 3):

        cols = st.columns(3)

        for col, card in zip(
            cols,
            g["choices"][i:i+3]
        ):

            with col:

                with st.container(border=True):

                    selected = card in g["selected"]

                    if g["checked"]:

                        if card in correct:

                            st.success(
                                "정답 카드 · " + card
                            )

                        elif selected:

                            st.error(
                                "이번 주제와 다른 카드 · "
                                + card
                            )

                        else:

                            st.caption(card)

                        st.write(CARDS[card])

                    else:

                        st.write("🧪 " + card)

                        st.caption(CARDS[card])

                        label = (
                            "✅ 선택됨"
                            if selected
                            else "선택하기"
                        )

                        if st.button(
                            label,
                            key="card_" + card,
                            use_container_width=True
                        ):

                            if selected:

                                g["selected"].remove(card)

                            elif len(g["selected"]) < 3:

                                g["selected"].append(card)

                            st.rerun()

    st.divider()

    st.subheader("성분 카드 선택 현황")

    st.progress(
        len(g["selected"]) / 3
    )

    st.write(
        "선택한 카드:",
        ", ".join(g["selected"])
        or "없음"
    )

    if not g["checked"]:

        if st.button(
            "정답 확인",
            disabled=len(g["selected"]) != 3,
            use_container_width=True
        ):

            g["ingredient_score"] = sum(
                (x in correct)
                == (x in g["selected"])
                for x in g["choices"]
            )

            g["checked"] = True

            st.rerun()

    else:

        st.metric(
            "카드 분류 점수",
            f'{g["ingredient_score"]}/6'
        )

        st.caption(
            "정답 카드 선택과 다른 카드 제외를 "
            "각각 1점으로 계산합니다."
        )

        if st.button(
            "🚚 공정 탐구 시작",
            use_container_width=True
        ):

            g["page"] = "process"

            st.rerun()

# =====================================
# 9. 세 번째 화면: 제조 공정 탐구
# =====================================

elif g["page"] == "process":

    stage = g["stage"]

    st.header("🏭 제조 공정 탐구")

    st.caption(
        "제품: " + g["product"]
    )

    track(stage)

    st.progress(stage / 4)

    st.write(
        f"공정 진행률: {stage} / 4"
    )

    if stage < 4:

        (
            icon,
            name,
            desc,
            question,
            choices,
            answer,
            explanation
        ) = STAGES[stage]

        st.divider()

        st.title(icon)

        st.subheader(
            f"{stage + 1}. {name}"
        )

        st.write(desc)

        st.subheader("🧠 화학 미션")

        if stage not in g["answers"]:

            picked = st.radio(
                question,
                choices,
                index=None,
                key=f"quiz_{stage}_{g['product']}"
            )

            if st.button(
                "정답 제출",
                disabled=picked is None,
                use_container_width=True
            ):

                g["answers"][stage] = choices.index(
                    picked
                )

                st.rerun()

        else:

            if g["answers"][stage] == answer:

                st.success(
                    "🎉 정답! " + explanation
                )

            else:

                st.warning(
                    "정답: "
                    + choices[answer]
                    + " — "
                    + explanation
                )

            if st.button(
                "🚚 다음 공정으로 이동",
                use_container_width=True
            ):

                g["stage"] += 1

                if g["stage"] == 4:

                    g["page"] = "result"

                st.rerun()

# =====================================
# 10. 네 번째 화면: 최종 결과
# =====================================

elif g["page"] == "result":

    st.balloons()

    st.header("🎉 연구 완료!")

    track(4)

    emoji, topic, correct = PRODUCTS[
        g["product"]
    ]

    st.title(emoji)

    st.subheader(
        g["product"] + " 연구 인증서"
    )

    quiz_score = sum(
        g["answers"].get(i) == row[5]
        for i, row in enumerate(STAGES)
    )

    total = (
        g["ingredient_score"] + quiz_score
    ) * 10

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "성분 분류",
        f'{g["ingredient_score"]}/6'
    )

    col2.metric(
        "공정 퀴즈",
        f"{quiz_score}/4"
    )

    col3.metric(
        "총점",
        f"{total}/100"
    )

    st.progress(total / 100)

    st.divider()

    st.subheader("📋 연구 학습 결과")

    st.write(
        "**학습한 화학 개념:**",
        topic
    )

    st.write(
        "**정답 카드:**",
        ", ".join(correct)
    )

    if total == 100:

        st.success(
            "🏆 모든 미션을 정확하게 수행했습니다!"
        )

    else:

        st.info(
            "놓친 개념을 복습하고 "
            "다른 제품 연구에도 도전해 보세요."
        )

    st.caption(
        "점수는 학습 미션 결과이며 "
        "실제 제품의 품질이나 안전성을 "
        "나타내지 않습니다."
    )

    if st.button(
        "다른 제품 연구하기",
        use_container_width=True
    ):

        new_game()

        st.rerun()

# =====================================
# 11. 하단 정보
# =====================================

st.divider()

st.caption(
    "CHEMISTRY FACTORY | "
    "성분의 화학적 역할과 품질 검토 원리 학습"
)
