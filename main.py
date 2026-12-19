import streamlit as st

st.set_page_config(
    page_title="CHEMISTRY FACTORY",
    page_icon="🧪",
    layout="wide"
)

# -----------------------------
# 1. 화장품별 성분 데이터
# -----------------------------

products = {
    "앰플": {
        "emoji": "🧴",
        "description": "피부에 수분과 유효 성분을 전달하는 화장품",
        "ingredients": {
            "정제수": "화장품의 기본 용매로 여러 성분을 녹이는 데 사용돼.",
            "글리세린": "수분을 끌어당기는 성질을 가진 보습 성분이야.",
            "히알루론산": "수분을 유지하는 데 도움을 주는 성분이야.",
            "나이아신아마이드": "비타민 B3의 한 형태로 피부 관리 제품에 활용돼.",
            "점증제": "제품의 점도와 질감을 조절하는 성분이야.",
            "보존제": "미생물에 의한 오염을 억제하는 데 사용돼."
        }
    },

    "선크림": {
        "emoji": "☀️",
        "description": "자외선으로부터 피부를 보호하는 화장품",
        "ingredients": {
            "정제수": "수상 성분을 구성하는 기본 용매야.",
            "산화아연": "자외선 차단에 활용되는 무기 자외선 차단 성분이야.",
            "이산화티타늄": "자외선 차단에 활용되는 무기 안료이자 차단 성분이야.",
            "유화제": "물과 기름처럼 잘 섞이지 않는 성분을 섞이도록 도와줘.",
            "보습제": "제품의 보습감을 높이는 데 사용돼.",
            "피막형성제": "피부 표면에 균일한 막을 형성하도록 도와줘."
        }
    },

    "파운데이션 / 쿠션": {
        "emoji": "💄",
        "description": "피부 톤과 색을 보정하는 베이스 메이크업 제품",
        "ingredients": {
            "정제수": "여러 수용성 성분을 녹이는 기본 용매야.",
            "산화철": "파운데이션의 색을 표현하는 대표적인 색소야.",
            "이산화티타늄": "색상과 커버력에 영향을 주는 백색 안료야.",
            "분산제": "색소 입자가 고르게 퍼지도록 도와줘.",
            "유화제": "물과 기름 성분이 안정적으로 섞이도록 도와줘.",
            "피막형성제": "피부 위에 제품이 균일하게 밀착되도록 도와줘."
        }
    }
}

# -----------------------------
# 2. 제조 공정 데이터
# -----------------------------

processes = [
    {
        "name": "원료 준비",
        "description": "선택한 원료를 확인하고 제조에 사용할 수 있도록 준비해요.",
        "emoji": "🧪"
    },
    {
        "name": "혼합 및 배합",
        "description": "각 성분의 특성을 고려하여 균일하게 혼합하는 과정이에요.",
        "emoji": "⚗️"
    },
    {
        "name": "제품 안정화",
        "description": "제품의 균일한 상태와 안정성을 확인하는 과정이에요.",
        "emoji": "🔬"
    },
    {
        "name": "품질 검사 및 포장",
        "description": "제품의 품질을 검사하고 용기에 담아 완성해요.",
        "emoji": "📦"
    }
]

# -----------------------------
# 3. 게임 상태 저장
# -----------------------------

if "page" not in st.session_state:
    st.session_state.page = "home"

if "product" not in st.session_state:
    st.session_state.product = None

if "selected" not in st.session_state:
    st.session_state.selected = []

if "stage" not in st.session_state:
    st.session_state.stage = 0


# -----------------------------
# 4. 공통 제목
# -----------------------------

st.title("🧪 CHEMISTRY FACTORY")
st.caption("나만의 화장품 연구소")

st.divider()


# -----------------------------
# 5. 첫 번째 화면: 제품 선택
# -----------------------------

if st.session_state.page == "home":

    st.header("어떤 화장품을 만들까요?")
    st.write("원하는 제품을 선택하고 연구를 시작해 보세요!")

    col1, col2, col3 = st.columns(3)

    choices = [
        ("앰플", col1),
        ("선크림", col2),
        ("파운데이션 / 쿠션", col3)
    ]

    for name, col in choices:
        with col:
            info = products[name]

            st.subheader(info["emoji"] + " " + name)
            st.write(info["description"])

            if st.button(
                f"{name} 만들기",
                key=f"product_{name}",
                use_container_width=True
            ):
                st.session_state.product = name
                st.session_state.selected = []
                st.session_state.stage = 0
                st.session_state.page = "ingredients"
                st.rerun()


# -----------------------------
# 6. 두 번째 화면: 성분 선택
# -----------------------------

elif st.session_state.page == "ingredients":

    product = st.session_state.product
    info = products[product]

    st.header(f"{info['emoji']} {product} 연구소")
    st.write("필요한 성분을 모두 선택해 주세요.")
    st.info("성분 버튼에 마우스를 올리면 성분 설명을 확인할 수 있어요.")

    st.subheader("🧴 성분 보관실")

    ingredient_names = list(info["ingredients"].keys())

    # 성분 버튼을 3열로 배치
    cols = st.columns(3)

    for i, ingredient in enumerate(ingredient_names):
        with cols[i % 3]:

            is_selected = ingredient in st.session_state.selected

            if is_selected:
                label = f"✅ 🧴 {ingredient}"
            else:
                label = f"🧴 {ingredient}"

            if st.button(
                label,
                key=f"ingredient_{product}_{ingredient}",
                help=info["ingredients"][ingredient],
                use_container_width=True
            ):
                if is_selected:
                    st.session_state.selected.remove(ingredient)
                else:
                    st.session_state.selected.append(ingredient)

                st.rerun()

    st.divider()

    st.subheader("선택한 성분")

    if st.session_state.selected:
        for ingredient in st.session_state.selected:
            st.write(f"✔️ {ingredient}")
    else:
        st.write("아직 선택한 성분이 없어요.")

    selected_count = len(st.session_state.selected)
    total_count = len(ingredient_names)

    st.progress(selected_count / total_count)
    st.write(f"선택 현황: {selected_count} / {total_count}")

    # 모든 성분 선택 시 다음 단계로 이동
    if selected_count == total_count:

        st.success("모든 성분을 선택했어요! 제조를 시작할 수 있어요.")

        if st.button("🚚 제조 공정 시작하기", use_container_width=True):
            st.session_state.page = "process"
            st.session_state.stage = 0
            st.rerun()

    else:
        st.warning("아직 선택하지 않은 성분이 있어요!")

    if st.button("← 제품 선택으로 돌아가기"):
        st.session_state.page = "home"
        st.session_state.selected = []
        st.rerun()


# -----------------------------
# 7. 세 번째 화면: 제조 공정
# -----------------------------

elif st.session_state.page == "process":

    product = st.session_state.product
    info = products[product]

    st.header("🏭 화장품 제조 공정")
    st.subheader(f"제조 제품: {product}")

    st.write("선택한 성분을 바탕으로 제조 과정을 진행해요.")

    # 공정 진행 상태
    current_stage = st.session_state.stage
    total_stages = len(processes)

    st.progress(current_stage / total_stages)

    st.write(f"공정 진행률: {current_stage}/{total_stages}")

    # 트럭의 이동 경로
    st.subheader("🚚 운송 및 제조 현황")

    truck_cols = st.columns(4)

    for i, process in enumerate(processes):
        with truck_cols[i]:

            if current_stage > i:
                st.success(f"✅ {process['name']}")
            elif current_stage == i:
                st.info(f"🚚 {process['name']}")
            else:
                st.write(f"⬜ {process['name']}")

    st.divider()

    # 현재 공정 설명
    if current_stage < total_stages:

        current = processes[current_stage]

        st.markdown(
            f"<h1 style='text-align:center; font-size:75px;'>"
            f"{current['emoji']} 🚚</h1>",
            unsafe_allow_html=True
        )

        st.subheader(f"{current_stage + 1}. {current['name']}")
        st.write(current["description"])

        st.info(
            f"현재 공정에서는 {product}의 "
            f"제조 과정을 학습하고 있어요."
        )

        if st.button("다음 공정으로 이동하기", use_container_width=True):
            st.session_state.stage += 1
            st.rerun()

    # 모든 공정 완료
    else:

        st.balloons()

        st.success("🎉 화장품 제조가 완료되었습니다!")

        st.markdown(
            f"<h1 style='text-align:center; font-size:80px;'>"
            f"{info['emoji']}</h1>",
            unsafe_allow_html=True
        )

        st.header(f"{product} 완성!")

        st.write("이번 제조 과정에서 선택한 성분:")

        for ingredient in st.session_state.selected:
            st.write(f"✔️ {ingredient}")

        st.write("모든 공정을 완료했어요!")

        if st.button("다른 화장품 만들기", use_container_width=True):
            st.session_state.page = "home"
            st.session_state.product = None
            st.session_state.selected = []
            st.session_state.stage = 0
            st.rerun()
