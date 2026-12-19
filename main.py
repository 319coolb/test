
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CHEMISTRY FACTORY",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 CHEMISTRY FACTORY")

st.caption(
    "나만의 가상 화장품을 디자인하는 "
    "인터랙티브 연구소"
)

components.html(r"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #eef2f6;
    color: #203344;
    font-family: system-ui, sans-serif;
}

.app {
    max-width: 1100px;
    margin: auto;
    padding: 16px;
    display: grid;
    gap: 14px;
}

.panel {
    background: white;
    border: 1px solid #dce5ec;
    border-radius: 16px;
    padding: 18px;
}

h2 {
    font-size: 19px;
    margin: 0 0 12px;
}

p {
    margin: 6px 0;
    font-size: 14px;
    line-height: 1.55;
    color: #536675;
}

button {
    font: inherit;
    cursor: pointer;
    border: 1px solid #c9d9e2;
    border-radius: 12px;
    padding: 12px;
    color: #203344;
    background: white;
    font-weight: 650;
}

button:hover:not(:disabled) {
    background: #e4f5f3;
}

button:disabled {
    opacity: .43;
    cursor: not-allowed;
}

.primary {
    background: #087e83;
    color: white;
    border: none;
}

.primary:hover:not(:disabled) {
    background: #076368;
}

.active {
    outline: 2px solid #0a969b;
    background: #e8faf9;
}

.products {
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 8px;
}

.products button {
    display: grid;
    gap: 3px;
    justify-items: center;
    font-size: 13px;
}

.producticon {
    font-size: 29px;
}

.columns {
    display: grid;
    grid-template-columns: 1fr 1.55fr;
    gap: 14px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 8px;
}

.card {
    text-align: left;
    font-size: 13px;
    min-height: 74px;
    display: grid;
    gap: 5px;
}

.card small {
    font-weight: 400;
    color: #526779;
    font-size: 11px;
}

.dot {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 5px;
    background: var(--c);
}

/* 가상 공장 */

.factory {
    background: linear-gradient(
        180deg,
        #263b4c,
        #132331
    );

    color: #e9f8fb;
    border-radius: 14px;
    padding: 14px;
    overflow: hidden;
}

.factory h2 {
    color: #f3fbfc;
}

.factory p {
    color: #bbd3dc;
}

.stations {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 5px;
    margin: 8px 0 12px;
}

.station {
    font-size: 11px;
    padding: 9px 4px;
    border: 1px solid #4a6474;
    border-radius: 8px;
    text-align: center;
    color: #adc1c9;
}

.station.on {
    background: #087e83;
    color: white;
    border-color: #6ee1d4;
}

.station.done {
    background: #315e62;
    color: white;
}

.stage {
    height: 230px;
    position: relative;
    overflow: hidden;

    background: repeating-linear-gradient(
        90deg,
        transparent 0 49px,
        #ffffff08 50px 51px
    );

    border: 1px solid #4a6474;
    border-radius: 12px;
}

.road {
    position: absolute;
    height: 45px;
    bottom: 13px;
    left: 5%;
    right: 5%;
    border-top: 2px solid #607d8b;
    border-bottom: 2px solid #607d8b;

    background: repeating-linear-gradient(
        90deg,
        #344b5c 0 23px,
        #253848 24px 26px
    );
}

/* 운송 트럭 */

.truck {
    position: absolute;
    left: 8%;
    bottom: 33px;
    font-size: 44px;
    transform: scaleX(-1);
    z-index: 4;
}

/* 제조기 */

.machine {
    position: absolute;
    left: 42%;
    top: 25px;
    width: 115px;
    height: 145px;
    transform: translateX(-50%);

    background: linear-gradient(
        145deg,
        #637d8b,
        #283e4e
    );

    border: 3px solid #829aa6;
    border-radius: 18px;
    box-shadow: 0 10px 25px #0004;
}

.lamp {
    height: 10px;
    width: 10px;
    border-radius: 50%;
    background: #74ddc9;
    margin: 9px auto;
    box-shadow: 0 0 12px #4effd7;
}

.window {
    width: 82px;
    height: 87px;
    position: relative;
    overflow: hidden;
    margin: auto;
    background: #132c39;
    border: 3px solid #a6c6cb;
    border-radius: 12px;
}

.swirl {
    position: absolute;
    inset: 15px;
    border: 8px solid #66d4c2;
    border-top-color: #f2c77e;
    border-right-color: #b7a3ed;
    border-radius: 50%;
    opacity: .65;
}

.particles {
    position: absolute;
    inset: 0;
    display: grid;
    place-content: center;
    grid-template-columns: repeat(3, 12px);
    gap: 6px;
}

.particles i {
    display: block;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: var(--c);
}

.nozzle {
    height: 12px;
    width: 30px;
    background: #afc5ce;
    border-radius: 0 0 5px 5px;
    margin: 3px auto;
}

/* 제품 포장 */

.pack {
    position: absolute;
    left: 78%;
    top: 66px;
    transform: translateX(-50%);
    display: flex;
    align-items: center;
    flex-direction: column;
    gap: 3px;
    opacity: .35;
}

.package {
    width: 58px;
    height: 95px;

    background:
        linear-gradient(
            90deg,
            #ffffff8a,
            transparent 36%,
            #00000022
        ),
        var(--pack, #69b4a8);

    border: 2px solid #f4f9f9;
    border-radius: 12px 12px 16px 16px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 8px 15px #0002;
}

.package:before {
    content: "";
    position: absolute;
    top: -16px;
    background: #e2e9ed;
    width: 37px;
    height: 17px;
    border-radius: 6px 6px 2px 2px;
    border: 1px solid #a6b2bb;
}

.package.tube {
    width: 65px;
    height: 100px;
    border-radius: 9px 9px 24px 24px;
    clip-path: polygon(
        0 0,
        100% 0,
        84% 100%,
        16% 100%
    );
}

.package.tube:before {
    display: none;
}

.package.jar {
    height: 58px;
    width: 79px;
    border-radius: 12px 12px 16px 16px;
}

.package.jar:before {
    top: -13px;
    width: 79px;
    height: 15px;
}

.package.compact {
    height: 37px;
    width: 85px;
    border-radius: 50% 50% 22% 22%;
}

.package.compact:before {
    display: none;
}

.package.stick {
    width: 40px;
    height: 93px;
    border-radius: 9px;
}

.label {
    color: #18434b;
    background: #ffffffd9;
    font-size: 8px;
    width: 85%;
    min-height: 32px;
    border-radius: 3px;
    padding: 4px;
    text-align: center;
    overflow-wrap: anywhere;
}

#drop {
    border: 2px dashed #8ac5c6;
    border-radius: 12px;
    background: #f1fafa;
    min-height: 76px;
    padding: 12px;
    margin: 10px 0;
    color: #23545a;
    font-size: 13px;
}

#drop.over {
    background: #bce9e6;
}

.tags {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 5px;
}

.tag {
    padding: 5px 9px;
    background: #d6efed;
    border-radius: 100px;
    color: #245559;
    font-size: 12px;
}

.controls {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin: 12px 0;
}

.controls button {
    flex: 1;
    min-width: 115px;
}

.design {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}

input[type=text] {
    width: 100%;
    border-radius: 9px;
    border: 1px solid #cbd9e2;
    padding: 10px;
    margin: 6px 0;
    font: inherit;
}

.colors {
    display: flex;
    gap: 8px;
    margin-top: 8px;
}

.swatch {
    border: 2px solid white;
    outline: 1px solid #c5d6da;
    width: 34px;
    height: 34px;
    padding: 0;
    border-radius: 50%;
    background: var(--c);
}

.swatch.chosen {
    outline: 3px solid #087e83;
}

.final {
    display: none;
    text-align: center;
    background: #e6f5f2;
    border-radius: 12px;
    padding: 20px;
    margin-top: 12px;
    color: #18434b;
}

.final .package {
    margin: 30px auto 14px;
    transform: scale(1.2);
}

.note {
    font-size: 12px;
    color: #5b6e7d;
}

/* ==================================
   움직이는 애니메이션
   ================================== */

@keyframes drive {
    0% {left: 8%;}
    100% {left: 36%;}
}

@keyframes rotate {
    to {transform: rotate(360deg);}
}

@keyframes bounce {
    0%, 100% {
        transform: translateY(8px);
    }

    50% {
        transform: translateY(-9px);
    }
}

@keyframes arrive {
    0% {
        left: 42%;
        opacity: 0;
    }

    25% {
        opacity: 1;
    }

    100% {
        left: 78%;
        opacity: 1;
    }
}

@keyframes pulse {
    50% {
        box-shadow: 0 0 20px #64f7d7;
    }
}

@keyframes pop {
    0% {
        transform: scale(.7);
        opacity: 0;
    }

    100% {
        transform: scale(1);
        opacity: 1;
    }
}

.stage.transport .truck {
    animation: drive 1.7s ease-in-out forwards;
}

.stage.mixing .truck,
.stage.packing .truck,
.stage.packed .truck,
.stage.transported .truck {
    left: 36%;
}

.stage.mixing .swirl {
    animation: rotate .45s linear infinite;
}

.stage.mixing .particles i {
    animation: bounce .5s ease-in-out infinite;
    animation-delay: calc(var(--i) * .1s);
}

.stage.mixing .lamp {
    animation: pulse .5s infinite;
}

.stage.packing .pack {
    animation: arrive 1.8s ease-in-out forwards;
}

.stage.packed .pack {
    opacity: 1;
}

.final.visible {
    display: block;
    animation: pop .6s ease-out;
}

@media(max-width:760px) {

    .products {
        grid-template-columns: repeat(3, 1fr);
    }

    .columns,
    .design {
        grid-template-columns: 1fr;
    }

    .app {
        padding: 8px;
    }
}

@media(prefers-reduced-motion:reduce) {
    * {
        animation-duration: .01ms !important;
    }
}

</style>
</head>

<body>

<div class="app">

    <section class="panel">

        <h2>1. 화장품 선택</h2>

        <div class="products" id="products"></div>

    </section>

    <div class="columns">

        <section class="panel">

            <h2>2. 원료 역할 카드</h2>

            <p>
                카드를 클릭하거나
                가상 투입 칸으로 드래그하세요.
            </p>

            <div class="cards" id="cards"></div>

            <div id="drop">

                🧪 가상 원료 투입 칸

                <div class="tags" id="tags"></div>

            </div>

            <p id="detail">
                카드를 선택하면 화학적 역할을
                확인할 수 있습니다.
            </p>

            <button id="clear">
                선택 초기화
            </button>

        </section>

        <section class="panel">

            <div class="factory">

                <h2>3. 가상 제조 라인</h2>

                <div class="stations" id="stations">

                    <div class="station">
                        원료 보관
                    </div>

                    <div class="station">
                        운송
                    </div>

                    <div class="station">
                        혼합 모션
                    </div>

                    <div class="station">
                        포장
                    </div>

                </div>

                <div class="stage" id="stage">

                    <div class="road"></div>

                    <div class="truck">🚚</div>

                    <div class="machine">

                        <div class="lamp"></div>

                        <div class="window">

                            <div class="swirl"></div>

                            <div
                                class="particles"
                                id="particles">
                            </div>

                        </div>

                        <div class="nozzle"></div>

                    </div>

                    <div class="pack">

                        <div
                            class="package bottle"
                            id="linePack">

                            <div
                                class="label"
                                id="lineLabel">
                                LAB
                            </div>

                        </div>

                        <p>가상 제품</p>

                    </div>

                </div>

                <p id="status" role="status">
                    원료 역할 카드를 선택하고
                    운송을 시작하세요.
                </p>

            </div>

            <div class="controls">

                <button
                    class="primary"
                    id="transport"
                    disabled>
                    🚚 운송 시작
                </button>

                <button
                    class="primary"
                    id="mix"
                    disabled>
                    ⚙️ 혼합 모션
                </button>

                <button
                    class="primary"
                    id="pack"
                    disabled>
                    📦 제품 포장
                </button>

            </div>

            <p class="note">
                실제 제조법이 아닌 시각적 학습
                시뮬레이션입니다.
                카드 선택은 배합표나 품질 판정을
                의미하지 않습니다.
            </p>

        </section>

    </div>

    <section class="panel">

        <h2>4. 나만의 패키지 디자인</h2>

        <div class="design">

            <div>

                <label for="brand">
                    제품 이름
                </label>

                <input
                    type="text"
                    id="brand"
                    maxlength="18"
                    value="MY CHEM LAB">

            </div>

            <div>

                <p>용기 색상</p>

                <div class="colors" id="colors"></div>

            </div>

        </div>

        <div class="controls">

            <button
                class="primary"
                id="finish"
                disabled>
                ✨ 나만의 제품 완성
            </button>

            <button id="reset">
                새 제품 만들기
            </button>

        </div>

        <div class="final" id="final">

            <h2>🎉 제품 디자인 완성!</h2>

            <div
                class="package bottle"
                id="finalPack">

                <div
                    class="label"
                    id="finalLabel">
                </div>

            </div>

            <strong id="finalName"></strong>

            <p id="finalCards"></p>

            <p class="note">
                가상 디자인 결과물이며
                실제 사용 가능한 제품이 아닙니다.
            </p>

        </div>

    </section>

</div>

<script>

// ====================================
// 제품 및 성분 데이터
// ====================================

const products = [

    ["앰플", "🧴", "bottle"],

    ["선크림", "☀️", "tube"],

    ["쿠션", "💄", "compact"],

    ["토너", "💧", "bottle"],

    ["크림", "🫙", "jar"],

    ["립밤", "💄", "stick"]

];

const cards = [

    [
        "글리세린",
        "수분과 상호작용하는 보습제",
        "#6adac6"
    ],

    [
        "정제수",
        "수용성 물질의 용매",
        "#73b9ef"
    ],

    [
        "히알루론산",
        "물과 결합하는 고분자",
        "#b4a1ec"
    ],

    [
        "산화철",
        "색을 표현하는 안료",
        "#d58b6d"
    ],

    [
        "유화제",
        "물과 기름의 혼합 상태 안정화",
        "#f0c46e"
    ],

    [
        "점증제",
        "점도와 질감 조절",
        "#9abc81"
    ],

    [
        "분산제",
        "입자를 고르게 분산",
        "#c8a0ac"
    ],

    [
        "피막형성제",
        "표면에 막을 형성",
        "#88aece"
    ]

];

const palette = [
    "#69b4a8",
    "#b8a3d9",
    "#e8b1ad",
    "#edc77e",
    "#91bde1",
    "#a8b6bc"
];

// ====================================
// 게임 상태
// ====================================

const $ = id => document.getElementById(id);

let chosen = 0;

let selected = [];

let phase = 0;

let busy = false;

let color = palette[0];

let timer = null;

// ====================================
// 화면 렌더링
// ====================================

function draw() {

    $("products").innerHTML = products.map(

        (p,i) =>
            '<button data-product="'+ i +
            '" class="'+ (i === chosen ? 'active' : '') +
            '" '+ (busy ? 'disabled' : '') +
            '><span class="producticon">' +
            p[1] +
            '</span>' +
            p[0] +
            '</button>'

    ).join("");

    $("cards").innerHTML = cards.map(

        (c,i) =>
            '<button class="card '+
            (selected.includes(i) ? 'active' : '') +
            '" data-card="'+ i +
            '" draggable="'+ (!busy && phase === 0) +
            '" '+ (busy || phase !== 0 ? 'disabled' : '') +
            '><span><i class="dot" style="--c:'+
            c[2] +
            '"></i>'+
            c[0]+
            '</span><small>'+
            c[1]+
            '</small></button>'

    ).join("");

    $("tags").innerHTML = selected.map(

        i => '<span class="tag">'+
             cards[i][0]+
             '</span>'

    ).join("");

    $("particles").innerHTML = selected.map(

        (x,i) => '<i style="--c:'+
                 cards[x][2]+
                 ';--i:'+i+'"></i>'

    ).join("");

    $("colors").innerHTML = palette.map(

        c => '<button class="swatch '+
             (color === c ? 'chosen' : '')+
             '" style="--c:'+c+
             ';background:'+c+
             '" data-color="'+c+
             '" aria-label="용기 색상 '+c+
             '"></button>'

    ).join("");

    document.querySelectorAll(".station").forEach(

        (x,i) => {
            x.className =
                "station " +
                (
                    i < phase
                    ? "done"
                    : i === phase
                    ? "on"
                    : ""
                );
        }

    );

    $("transport").disabled =
        busy || phase !== 0 || !selected.length;

    $("mix").disabled =
        busy || phase !== 1;

    $("pack").disabled =
        busy || phase !== 2;

    $("finish").disabled =
        busy || phase !== 3;

    $("clear").disabled =
        busy || phase !== 0;

    updatePackage();

}

// ====================================
// 패키지 디자인
// ====================================

function updatePackage() {

    for (
        const id of ["linePack", "finalPack"]
    ) {

        $(id).className =
            "package " + products[chosen][2];

        $(id).style.setProperty(
            "--pack",
            color
        );

    }

    const name =
        $("brand").value.trim()
        || "MY CHEM LAB";

    $("lineLabel").textContent = name;

    $("finalLabel").textContent = name;

    $("finalName").textContent =
        name + " · " + products[chosen][0];

}

// ====================================
// 성분 카드 선택
// ====================================

function add(i) {

    if (
        busy ||
        phase !== 0 ||
        !cards[i]
    ) return;

    if (selected.includes(i)) {

        selected = selected.filter(x => x !== i);

    } else {

        selected.push(i);

    }

    $("detail").textContent =
        cards[i][0] +
        ": " +
        cards[i][1];

    draw();

}

// ====================================
// 초기화 기능
// ====================================

function restart() {

    clearTimeout(timer);

    busy = false;

    phase = 0;

    selected = [];

    $("stage").className = "stage";

    $("final").className = "final";

    $("status").textContent =
        "원료 역할 카드를 선택하고 운송을 시작하세요.";

    $("detail").textContent =
        "카드를 선택하면 화학적 역할을 확인할 수 있습니다.";

    draw();

}

// ====================================
// 애니메이션 실행
// ====================================

function run(animation, next, message, done) {

    if (busy) return;

    busy = true;

    $("stage").className =
        "stage " + animation;

    $("status").textContent = message;

    draw();

    timer = setTimeout(() => {

        busy = false;

        phase = next;

        if (next === 3) {

            $("stage").className =
                "stage packed";

        } else {

            $("stage").className =
                "stage transported";

        }

        $("status").textContent = done;

        draw();

    }, 1850);

}

// ====================================
// 제품 선택 이벤트
// ====================================

$("products").addEventListener("click", e => {

    const b = e.target.closest("[data-product]");

    if (!b || busy) return;

    chosen = Number(b.dataset.product);

    restart();

});

// ====================================
// 성분 선택 및 드래그 앤 드롭
// ====================================

$("cards").addEventListener("click", e => {

    const b = e.target.closest("[data-card]");

    if (b) {

        add(Number(b.dataset.card));

    }

});

$("cards").addEventListener("dragstart", e => {

    const b = e.target.closest("[data-card]");

    if (b) {

        e.dataTransfer.setData(
            "text/plain",
            b.dataset.card
        );

    }

});

$("drop").addEventListener("dragover", e => {

    e.preventDefault();

    $("drop").classList.add("over");

});

$("drop").addEventListener("dragleave", () => {

    $("drop").classList.remove("over");

});

$("drop").addEventListener("drop", e => {

    e.preventDefault();

    $("drop").classList.remove("over");

    const id = e.dataTransfer.getData("text/plain");

    if (
        id !== "" &&
        !selected.includes(Number(id))
    ) {

        add(Number(id));

    }

});

// ====================================
// 색상 및 제품명 설정
// ====================================

$("colors").addEventListener("click", e => {

    const b = e.target.closest("[data-color]");

    if (b) {

        color = b.dataset.color;

        draw();

    }

});

$("brand").addEventListener(
    "input",
    updatePackage
);

$("clear").onclick = () => {

    if (!busy && phase === 0) {

        selected = [];

        draw();

    }

};

// ====================================
// 제조 공정 버튼
// ====================================

$("transport").onclick = () =>

    run(
        "transport",
        1,
        "🚚 선택한 카드가 가상 연구실로 이동 중...",
        "도착 완료! 혼합 모션을 시작하세요."
    );

$("mix").onclick = () =>

    run(
        "mixing",
        2,
        "⚙️ 색상 입자와 회전 장치가 움직이는 중...",
        "가상 혼합 모션 완료! 포장 디자인을 확인하세요."
    );

$("pack").onclick = () =>

    run(
        "packing",
        3,
        "📦 컨베이어에서 가상 제품 이동 중...",
        "포장 완료! 나만의 제품 이름과 색상을 정하세요."
    );

// ====================================
// 최종 완성 제품
// ====================================

$("finish").onclick = () => {

    if (phase !== 3 || busy) return;

    updatePackage();

    $("finalCards").textContent =
        "탐구한 성분 역할: " +
        selected.map(i => cards[i][0]).join(" · ");

    $("final").className =
        "final visible";

    $("final").scrollIntoView({

        behavior: "smooth",

        block: "nearest"

    });

};

$("reset").onclick = restart;

draw();

</script>

</body>
</html>
""", height=940, scrolling=True)
