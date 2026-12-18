import math
import random
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="도형 탐험대 | 넓이와 대칭",
    page_icon="📐",
    layout="wide",
)

GRID_MIN = -6
GRID_MAX = 6
SHAPES = {
    "삼각형": [(-3, -2), (2, -2), (0, 3)],
    "직사각형": [(-3, -2), (3, -2), (3, 2), (-3, 2)],
    "평행사변형": [(-4, -2), (1, -2), (3, 2), (-2, 2)],
    "사다리꼴": [(-4, -2), (4, -2), (2, 2), (-2, 2)],
}
SHAPE_CONSTRAINTS = {
    "삼각형": "free",
    "직사각형": "rectangle",
    "평행사변형": "parallelogram",
    "사다리꼴": "trapezoid",
}
PIECE_COLORS = [
    {"fill": "#bfece5", "stroke": "#087f8c"},
    {"fill": "#ffe1d8", "stroke": "#e66c52"},
    {"fill": "#e7def8", "stroke": "#7659a6"},
    {"fill": "#dcecff", "stroke": "#3674b5"},
    {"fill": "#fff0c2", "stroke": "#b07c13"},
    {"fill": "#d9f1d8", "stroke": "#39824a"},
]
drag_polygon_component = components.declare_component(
    "drag_polygon",
    path=str(Path(__file__).parent / "components" / "drag_polygon"),
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;600;700;800&display=swap');
    :root { --ink:#172b4d; --muted:#718096; --teal:#087f8c; --coral:#ff8066; }
    html, body, [class*="css"] { font-family: 'DM Sans','Noto Sans KR',sans-serif; }
    .stApp { background: #f5f8fc; color: var(--ink); }
    [data-testid="stSidebar"] { background: #102a43; }
    [data-testid="stSidebar"] * { color: #eef7fb; }
    [data-testid="stSidebar"] [data-testid="stButton"] button {
      background:#087f8c !important; color:#fff !important;
      border:1px solid #5bc6b6 !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {
      background:#066c75 !important; border-color:#9df2e9 !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button:focus-visible {
      outline:2px solid #fff !important; outline-offset:2px;
    }
    .hero { padding: 1.7rem 2rem; border-radius: 22px; color: white;
      background: linear-gradient(115deg,#087f8c 0%,#16a6a1 55%,#5bc6b6 100%);
      margin: .25rem 0 1.5rem; box-shadow: 0 12px 30px #087f8c22; }
    .hero h1 { font-size: 2rem; margin: 0 0 .45rem; color:white; }
    .hero p { margin: 0; color:#e4fffa; font-size:1.04rem; }
    .eyebrow { font-size:.78rem; letter-spacing:.12em; font-weight:800; opacity:.85; }
    .card { background:white; border:1px solid #e6edf4; border-radius:18px;
      padding:1.1rem 1.25rem; box-shadow:0 5px 18px #152b4510; }
    .hint { color:#53657c; background:#e9f7f5; padding:.8rem 1rem;
      border-left:4px solid #13a39b; border-radius:8px; margin:.6rem 0 1rem; }
    .stButton > button { border-radius:10px; font-weight:700; }
    [class*="st-key-select_shape_"] button,
    .st-key-cut_shape_button button,
    [class*="st-key-reset_practice_"] button,
    [class*="st-key-reset_quiz_"] button {
      background:#e9f7f5 !important; color:#102a43 !important;
      border:1px solid #087f8c !important;
    }
    [class*="st-key-select_shape_"] button *,
    .st-key-cut_shape_button button *,
    [class*="st-key-reset_practice_"] button *,
    [class*="st-key-reset_quiz_"] button * { color:inherit !important; }
    [class*="st-key-select_shape_"] button:hover,
    .st-key-cut_shape_button button:hover,
    [class*="st-key-reset_practice_"] button:hover,
    [class*="st-key-reset_quiz_"] button:hover {
      background:#d1efeb !important;
    }
    [class*="st-key-select_shape_"] button[data-testid="stBaseButton-primary"] {
      background:#087f8c !important; color:#fff !important;
      border-color:#087f8c !important;
    }
    [class*="st-key-select_shape_"] button[data-testid="stBaseButton-primary"] * {
      color:#fff !important;
    }
    [class*="st-key-select_shape_"] button[data-testid="stBaseButton-primary"]:hover {
      background:#066c75 !important;
    }
    .st-key-cut_shape_button button[data-testid="stBaseButton-primary"] {
      background:#f0785d !important; color:#fff !important;
      border-color:#f0785d !important;
    }
    .st-key-cut_shape_button button[data-testid="stBaseButton-primary"] * {
      color:#fff !important;
    }
    .st-key-cut_shape_button button[data-testid="stBaseButton-primary"]:hover {
      background:#d85e46 !important;
    }
    .st-key-shape_measurements [data-testid="stMarkdownContainer"],
    .st-key-shape_measurements [data-testid="stMarkdownContainer"] *,
    .st-key-shape_measurements [data-testid="stCaptionContainer"],
    .st-key-shape_measurements [data-testid="stCaptionContainer"] *,
    .st-key-shape_measurements [data-testid="stMetric"],
    .st-key-shape_measurements [data-testid="stMetric"] * { color:#000 !important; }
    .st-key-quiz_selection [data-testid="stMarkdownContainer"],
    .st-key-quiz_selection [data-testid="stMarkdownContainer"] * {
      color:#000 !important;
    }
    [class*="st-key-area_answer_"] [data-testid="stWidgetLabel"],
    [class*="st-key-area_answer_"] [data-testid="stWidgetLabel"] * {
      color:#000 !important;
    }
    h2, h3 { color:#172b4d; }
    </style>
    """,
    unsafe_allow_html=True,
)


def polygon_area(points):
    return abs(
        sum(
            points[i][0] * points[(i + 1) % len(points)][1]
            - points[(i + 1) % len(points)][0] * points[i][1]
            for i in range(len(points))
        )
    ) / 2


def side_lengths(points):
    return [
        math.hypot(
            points[(i + 1) % len(points)][0] - point[0],
            points[(i + 1) % len(points)][1] - point[1],
        )
        for i, point in enumerate(points)
    ]


def interior_angles(points):
    angles = []
    orientation = sum(
        points[i][0] * points[(i + 1) % len(points)][1]
        - points[(i + 1) % len(points)][0] * points[i][1]
        for i in range(len(points))
    )
    for i, current in enumerate(points):
        previous = points[i - 1]
        following = points[(i + 1) % len(points)]
        first = (previous[0] - current[0], previous[1] - current[1])
        second = (following[0] - current[0], following[1] - current[1])
        denominator = math.hypot(*first) * math.hypot(*second)
        if denominator == 0:
            angles.append(0.0)
            continue
        cosine = sum(a * b for a, b in zip(first, second)) / denominator
        smaller_angle = math.degrees(math.acos(max(-1.0, min(1.0, cosine))))
        cross = first[0] * second[1] - first[1] * second[0]
        is_reflex = cross * orientation > 0
        angles.append(360 - smaller_angle if is_reflex else smaller_angle)
    return angles


def draw_grid(points=None, *, dashed=False, axis=None, label=None, height=440):
    points = points or []
    width = 560
    padding = 38
    span = width - 2 * padding
    step = span / (GRID_MAX - GRID_MIN)

    def to_svg(point):
        x, y = point
        return padding + (x - GRID_MIN) * step, padding + (GRID_MAX - y) * step

    lines = []
    for value in range(GRID_MIN, GRID_MAX + 1):
        x, y = to_svg((value, value))
        lines.append(
            f'<line x1="{x:.1f}" y1="{padding}" x2="{x:.1f}" y2="{width-padding}" class="grid"/>'
        )
        lines.append(
            f'<line x1="{padding}" y1="{y:.1f}" x2="{width-padding}" y2="{y:.1f}" class="grid"/>'
        )
    axis_lines = ""
    if axis == "vertical":
        x, _ = to_svg((0, 0))
        axis_lines = (
            f'<line x1="{x:.1f}" y1="{padding}" x2="{x:.1f}" '
            f'y2="{width-padding}" stroke="#ff8066" stroke-width="3"/>'
            f'<text x="{x + 8:.1f}" y="29" class="axis-label">대칭축</text>'
        )
    elif axis == "horizontal":
        _, y = to_svg((0, 0))
        axis_lines = (
            f'<line x1="{padding}" y1="{y:.1f}" x2="{width-padding}" '
            f'y2="{y:.1f}" stroke="#ff8066" stroke-width="3"/>'
            f'<text x="{width-100}" y="{y - 8:.1f}" class="axis-label">대칭축</text>'
        )
    polygon = ""
    dots = ""
    if points:
        mapped = [to_svg(point) for point in points]
        coordinates = " ".join(f"{x:.1f},{y:.1f}" for x, y in mapped)
        fill = "#bfece5" if not dashed else "#fff0eb"
        stroke = "#087f8c" if not dashed else "#f0785d"
        dash = 'stroke-dasharray="7 6"' if dashed else ""
        polygon = (
            f'<polygon points="{coordinates}" fill="{fill}" fill-opacity=".72" '
            f'stroke="{stroke}" stroke-width="3" stroke-linejoin="round" {dash}/>'
        )
        dots = "".join(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#087f8c"/>'
            f'<text x="{x + 8:.1f}" y="{y - 8:.1f}" class="point-label">'
            f'{chr(65 + index)}</text>'
            for index, (x, y) in enumerate(mapped)
        )
    caption = f'<text x="{padding}" y="{width-10}" class="caption">{label or ""}</text>'
    return f"""
    <svg viewBox="0 0 {width} {width}" role="img" aria-label="격자 위 도형"
      style="width:100%;height:auto;max-height:{height}px;background:#fff;border-radius:16px">
      <style>
        .grid {{ stroke:#dbe5ed;stroke-width:1.2 }}
        .point-label {{ font:700 13px sans-serif;fill:#087f8c }}
        .axis-label {{ font:700 13px sans-serif;fill:#e66c52 }}
        .caption {{ font:12px sans-serif;fill:#718096 }}
      </style>
      {''.join(lines)}{axis_lines}{polygon}{dots}{caption}
    </svg>
    """


def draggable_polygon(
    shape_name,
    initial_points,
    *,
    key_prefix=None,
    axis=None,
    constraint="free",
    cut_mode=False,
    pieces=None,
    original_pieces=None,
    show_reset=True,
    reset_label="처음 모양으로 되돌리기",
):
    state_key = (
        f"{key_prefix}_points_{shape_name}"
        if key_prefix
        else f"practice_points_{shape_name}"
    )
    widget_key_base = (
        f"{key_prefix}_drag_polygon_{shape_name}"
        if key_prefix
        else f"drag_polygon_{shape_name}"
    )
    reset_version_key = f"{widget_key_base}_reset_version"
    widget_key = (
        f"{widget_key_base}_{st.session_state.get(reset_version_key, 0)}"
        if show_reset
        else widget_key_base
    )
    reset_key = (
        f"reset_{key_prefix}_{shape_name}"
        if key_prefix
        else f"reset_{shape_name}"
    )
    points = st.session_state.get(state_key, initial_points)
    if show_reset and st.button(reset_label, key=reset_key):
        points = initial_points
        st.session_state[state_key] = points
        reset_version = st.session_state.get(reset_version_key, 0) + 1
        st.session_state[reset_version_key] = reset_version
        widget_key = f"{widget_key_base}_{reset_version}"
    updated_points = drag_polygon_component(
        points=points,
        shape_name=shape_name,
        constraint=constraint,
        min_coord=GRID_MIN,
        max_coord=GRID_MAX,
        height=540,
        axis=axis,
        cut_mode=cut_mode,
        pieces=pieces,
        original_pieces=original_pieces,
        piece_colors=PIECE_COLORS,
        key=widget_key,
        default=points,
    )
    if isinstance(updated_points, list):
        normalized_points = [
            (int(point[0]), int(point[1])) for point in updated_points
        ]
        if (
            len(normalized_points) == len(initial_points)
            and all(
                GRID_MIN <= x <= GRID_MAX and GRID_MIN <= y <= GRID_MAX
                for x, y in normalized_points
            )
        ):
            points = normalized_points
            st.session_state[state_key] = points
    elif isinstance(updated_points, dict):
        return updated_points
    return points


def split_polygon(points, cut_line):
    start, end = cut_line
    direction = (end[0] - start[0], end[1] - start[1])
    if math.hypot(*direction) < 1e-9:
        return None

    def signed_distance(point):
        return direction[0] * (point[1] - start[1]) - direction[1] * (
            point[0] - start[0]
        )

    def clip(keep_positive):
        clipped = []
        previous = points[-1]
        previous_distance = signed_distance(previous)
        previous_inside = (
            previous_distance >= -1e-9
            if keep_positive
            else previous_distance <= 1e-9
        )
        for current in points:
            current_distance = signed_distance(current)
            current_inside = (
                current_distance >= -1e-9
                if keep_positive
                else current_distance <= 1e-9
            )
            if current_inside != previous_inside:
                ratio = previous_distance / (
                    previous_distance - current_distance
                )
                clipped.append(
                    (
                        previous[0] + ratio * (current[0] - previous[0]),
                        previous[1] + ratio * (current[1] - previous[1]),
                    )
                )
            if current_inside:
                clipped.append(current)
            previous = current
            previous_distance = current_distance
            previous_inside = current_inside

        cleaned = []
        for point in clipped:
            if not cleaned or math.dist(point, cleaned[-1]) > 1e-8:
                cleaned.append(point)
        if len(cleaned) > 1 and math.dist(cleaned[0], cleaned[-1]) < 1e-8:
            cleaned.pop()
        return cleaned

    original_pieces = [clip(True), clip(False)]
    if any(len(piece) < 3 or polygon_area(piece) < 1e-8 for piece in original_pieces):
        return None

    length = math.hypot(*direction)
    normal = (-direction[1] / length, direction[0] / length)

    def fits(piece, offset):
        return all(
            GRID_MIN <= point[0] + offset[0] <= GRID_MAX
            and GRID_MIN <= point[1] + offset[1] <= GRID_MAX
            for point in piece
        )

    for piece_index in range(2):
        for sign in (1, -1):
            offset = (normal[0] * sign, normal[1] * sign)
            if fits(original_pieces[piece_index], offset):
                pieces = [list(piece) for piece in original_pieces]
                pieces[piece_index] = [
                    (x + offset[0], y + offset[1])
                    for x, y in pieces[piece_index]
                ]
                return {
                    "pieces": pieces,
                    "original_pieces": original_pieces,
                    "offset_piece": piece_index,
                    "original_points": list(points),
                }
    return None


def joined_shape(pieces, original_pieces, original_points):
    if len(pieces) != 2 or len(original_pieces) != 2:
        return None

    def translation(piece, original):
        if len(piece) != len(original) or not piece:
            return None
        offsets = [
            (point[0] - source[0], point[1] - source[1])
            for point, source in zip(piece, original)
        ]
        dx = sum(offset[0] for offset in offsets) / len(offsets)
        dy = sum(offset[1] for offset in offsets) / len(offsets)
        if any(math.hypot(x - dx, y - dy) > 1e-4 for x, y in offsets):
            return None
        return dx, dy

    shifts = [
        translation(piece, original)
        for piece, original in zip(pieces, original_pieces)
    ]
    if any(shift is None for shift in shifts):
        return None

    first, second = pieces
    for first_index, first_start in enumerate(first):
        first_end = first[(first_index + 1) % len(first)]
        for second_index, second_start in enumerate(second):
            second_end = second[(second_index + 1) % len(second)]
            if (
                math.dist(first_start, second_end) <= 0.2
                and math.dist(first_end, second_start) <= 0.2
            ):
                shift_x = sum(shift[0] for shift in shifts) / 2
                shift_y = sum(shift[1] for shift in shifts) / 2
                min_shift_x = max(GRID_MIN - point[0] for point in original_points)
                max_shift_x = min(GRID_MAX - point[0] for point in original_points)
                min_shift_y = max(GRID_MIN - point[1] for point in original_points)
                max_shift_y = min(GRID_MAX - point[1] for point in original_points)
                if (
                    shift_x < min_shift_x - 0.2
                    or shift_x > max_shift_x + 0.2
                    or shift_y < min_shift_y - 0.2
                    or shift_y > max_shift_y + 0.2
                ):
                    return None
                shift_x = min(max_shift_x, max(min_shift_x, shift_x))
                shift_y = min(max_shift_y, max(min_shift_y, shift_y))
                return [
                    (point[0] + shift_x, point[1] + shift_y)
                    for point in original_points
                ]
    return None


def complete_mission(mission_key):
    if not st.session_state.get(mission_key, False):
        st.session_state[mission_key] = True
        st.rerun()


def show_measurements(points, shape_name, pieces=None):
    if pieces:
        areas = [polygon_area(piece) for piece in pieces]
        perimeters = [sum(side_lengths(piece)) for piece in pieces]
        st.markdown("#### 📏 도형 측정 도구")
        metric_columns = st.columns(3)
        metric_columns[0].metric("두 조각의 넓이 합", f"{sum(areas):g} ㎠")
        metric_columns[1].metric("조각 수", f"{len(pieces)}개")
        metric_columns[2].metric("둘레의 합", f"{sum(perimeters):.1f} cm")
        st.caption("색상별로 각 조각의 넓이와 변의 길이·각의 크기를 확인할 수 있어요.")
        for index, piece in enumerate(pieces):
            color = PIECE_COLORS[index % len(PIECE_COLORS)]["stroke"]
            lengths = side_lengths(piece)
            angles = interior_angles(piece)
            st.markdown(
                f'<div style="border-left:4px solid {color};padding:.15rem .6rem;'
                f'margin:.6rem 0"><strong style="color:{color}">'
                f'■ 도형 조각 {index + 1}</strong></div>',
                unsafe_allow_html=True,
            )
            piece_columns = st.columns(3)
            piece_columns[0].metric("넓이", f"{areas[index]:g} ㎠")
            piece_columns[1].metric("변의 수", f"{len(piece)}개")
            piece_columns[2].metric("둘레", f"{perimeters[index]:.1f} cm")
            detail_columns = st.columns(2)
            detail_columns[0].markdown(
                "**변의 길이**  \n"
                + " · ".join(
                    f"{chr(65 + side)}–{chr(65 + (side + 1) % len(piece))}: "
                    f"{length:.1f} cm"
                    for side, length in enumerate(lengths)
                )
            )
            detail_columns[1].markdown(
                "**각의 크기**  \n"
                + " · ".join(
                    f"{chr(65 + vertex)}: {angle:.0f}°"
                    for vertex, angle in enumerate(angles)
                )
            )
        return
    if len(set(points)) != len(points):
        st.warning("꼭짓점 위치가 겹쳐 있어요. 서로 다른 격자점을 선택해 주세요.")
        return
    area = polygon_area(points)
    lengths = side_lengths(points)
    angles = interior_angles(points)
    st.markdown("#### 📏 도형 측정 도구")
    metric_columns = st.columns(3)
    metric_columns[0].metric("넓이", f"{area:g} ㎠")
    metric_columns[1].metric("변의 수", f"{len(points)}개")
    metric_columns[2].metric("둘레", f"{sum(lengths):.1f} cm")
    st.caption("격자 한 칸의 한 변을 1 cm로 계산해요.")
    detail_columns = st.columns(2)
    detail_columns[0].markdown(
        "**변의 길이**  \n"
        + " · ".join(f"{chr(65+i)}–{chr(65+(i+1)%len(points))}: {length:.1f} cm"
                     for i, length in enumerate(lengths))
    )
    detail_columns[1].markdown(
        "**각의 크기**  \n"
        + " · ".join(f"{chr(65+i)}: {angle:.0f}°" for i, angle in enumerate(angles))
    )
def render_practice(focus_mission=None):
    st.markdown(
        '<div class="hero"><div class="eyebrow">01 · SHAPE STUDIO</div>'
        '<h1>도형을 직접 만들어요</h1>'
        '<p>도형을 고르고 꼭짓점을 움직여 보세요. 변의 길이와 각, 넓이가 어떻게 달라질까요?</p></div>',
        unsafe_allow_html=True,
    )
    left, right = st.columns([1.05, 1])
    with left:
        button_columns = st.columns(4)
        selected_shape = st.session_state.get("practice_shape", "삼각형")
        if selected_shape not in SHAPES:
            selected_shape = "삼각형"
            st.session_state["practice_shape"] = selected_shape
        for column, shape_name in zip(button_columns, SHAPES):
            with column:
                if st.button(
                    shape_name,
                    key=f"select_shape_{shape_name}",
                    type="primary" if selected_shape == shape_name else "secondary",
                    use_container_width=True,
                ):
                    st.session_state["practice_shape"] = shape_name
        shape_name = st.session_state.get("practice_shape", "삼각형")
        st.markdown("#### 연습할 도형")
        st.markdown(
            '<div class="hint">💡 꼭짓점을 잡고 끌어 도형을 바꿔 보세요. '
            '마우스와 터치 모두 사용할 수 있어요.</div>',
            unsafe_allow_html=True,
        )
        if focus_mission == "vertex":
            st.info("미션 단계: 모눈종이에서 꼭짓점을 하나 움직여 보세요.")
        points_key = f"practice_points_{shape_name}"
        cut_data_key = f"practice_cut_data_{shape_name}"
        cut_mode_key = f"practice_cut_mode_{shape_name}"
        cut_line_key = f"practice_cut_line_{shape_name}"
        cut_message_key = f"practice_cut_message_{shape_name}"
        initial_points = SHAPES[shape_name]
        points = st.session_state.get(points_key, initial_points)
        cut_data = st.session_state.get(cut_data_key)
        cut_mode = st.session_state.get(cut_mode_key, False)
        cut_line = st.session_state.get(cut_line_key)

        if focus_mission == "cut":
            st.info("미션 단계: ‘도형 자르기’를 누르고 모눈에 자를 선을 그어 보세요.")
        elif focus_mission == "attach":
            if cut_data:
                st.info("미션 단계: 두 조각의 잘린 면을 맞춰 붙여 보세요.")
            else:
                st.info("먼저 ‘도형 자르기’로 도형을 나누면 조각을 붙일 수 있어요.")
        if cut_data:
            st.caption("조각을 드래그해 잘린 자리에 맞추면 자동으로 붙어요.")
        elif cut_mode:
            st.caption(
                "모눈에서 자를 선의 시작점부터 끝점까지 드래그한 뒤 "
                "‘자르기 완료’를 누르세요."
            )
        cut_button_label = (
            "✂️ 자르기 완료"
            if cut_line
            else ("✂️ 자르기 취소" if cut_mode else "✂️ 도형 자르기")
        )
        clicked_cut = st.button(
            cut_button_label,
            key="cut_shape_button",
            type="primary" if cut_line else "secondary",
            disabled=bool(cut_data),
            use_container_width=True,
        )
        if clicked_cut:
            if cut_line:
                split_data = split_polygon(points, cut_line)
                st.session_state.pop(f"drag_polygon_{shape_name}", None)
                if split_data is None:
                    st.session_state[cut_message_key] = (
                        "도형을 두 부분으로 나누고 조각 사이에 한 칸을 둘 수 있는 선을 그어 주세요."
                    )
                    st.session_state[cut_line_key] = None
                else:
                    st.session_state[cut_data_key] = split_data
                    st.session_state[cut_mode_key] = False
                    st.session_state[cut_line_key] = None
                    st.session_state[cut_message_key] = None
                    complete_mission("mission_shape_cut")
            elif cut_mode:
                st.session_state[cut_mode_key] = False
                st.session_state[cut_line_key] = None
                st.session_state.pop(f"drag_polygon_{shape_name}", None)
            else:
                st.session_state[cut_mode_key] = True
                st.session_state[cut_line_key] = None
                st.session_state[cut_message_key] = None
        cut_data = st.session_state.get(cut_data_key)
        cut_mode = st.session_state.get(cut_mode_key, False)
        cut_line = st.session_state.get(cut_line_key)
        if st.session_state.get(cut_message_key):
            st.warning(st.session_state[cut_message_key])
        if st.button("처음 모양으로 되돌리기", key=f"reset_practice_{shape_name}"):
            st.session_state[points_key] = initial_points
            st.session_state[cut_data_key] = None
            st.session_state[cut_mode_key] = False
            st.session_state[cut_line_key] = None
            st.session_state[cut_message_key] = None
            st.session_state.pop(f"drag_polygon_{shape_name}", None)
            points = initial_points
            cut_data = None
            cut_mode = False
            cut_line = None
    with right:
        component_state = draggable_polygon(
            shape_name,
            points,
            constraint=SHAPE_CONSTRAINTS[shape_name],
            cut_mode=cut_mode,
            pieces=cut_data["pieces"] if cut_data else None,
            original_pieces=cut_data["original_pieces"] if cut_data else None,
            show_reset=False,
        )
    if isinstance(component_state, dict):
        if "cut_line" in component_state and cut_mode and not cut_data:
            new_cut_line = [
                [int(point[0]), int(point[1])]
                for point in component_state["cut_line"]
            ]
            if new_cut_line != st.session_state.get(cut_line_key):
                st.session_state[cut_line_key] = new_cut_line
                st.rerun()
        elif "pieces" in component_state and cut_data:
            reassembled_points = joined_shape(
                component_state["pieces"],
                cut_data["original_pieces"],
                cut_data["original_points"],
            )
            if reassembled_points is not None:
                st.session_state[points_key] = reassembled_points
                st.session_state[cut_data_key] = None
                complete_mission("mission_shape_attached")
                st.rerun()
            else:
                cut_data["pieces"] = component_state["pieces"]
                st.session_state[cut_data_key] = cut_data
    elif isinstance(component_state, list) and component_state != points:
        complete_mission("mission_vertex_moved")
    pieces = st.session_state.get(cut_data_key)
    with left:
        with st.container(key="shape_measurements"):
            show_measurements(
                st.session_state.get(points_key, initial_points),
                shape_name,
                pieces=pieces["pieces"] if pieces else None,
            )


def new_symmetry_question():
    initial_answer = [(1, -2), (4, -2), (4, 2), (2, 2)]
    while True:
        left = random.randint(-5, -3)
        right = random.randint(-2, -1)
        bottom = random.randint(-5, -1)
        top = random.randint(1, 5)
        upper_left = random.randint(left, right - 1)
        question = [
            (left, bottom),
            (right, bottom),
            (right, top),
            (upper_left, top),
        ]
        reflected = [(-x, y) for x, y in question]
        if sorted(reflected) != sorted(initial_answer):
            return question


def new_copy_question():
    initial_answer = [(-3, -2), (2, -2), (2, 2), (-3, 2)]
    while True:
        left = random.randint(-4, -2)
        width = random.randint(3, 6)
        bottom = random.randint(-4, -1)
        top = random.randint(1, 5)
        slant = random.randint(-1, 1)
        question = [
            (left, bottom),
            (left + width, bottom),
            (left + width + slant, top),
            (left + slant, top),
        ]
        if question != initial_answer:
            return question


def new_area_question():
    shape_name = random.choice(
        ["삼각형", "직사각형", "평행사변형", "사다리꼴"]
    )
    if shape_name == "삼각형":
        left = random.randint(-5, -3)
        right = left + random.choice([4, 6])
        bottom = random.randint(-5, -2)
        top = random.randint(1, 5)
        apex_x = random.randint(left + 1, right - 1)
        points = [(left, bottom), (right, bottom), (apex_x, top)]
        hint = (
            "밑변과 그 밑변에 수직인 높이를 찾아보세요. "
            "삼각형의 넓이는 밑변 × 높이 ÷ 2예요."
        )
    elif shape_name == "직사각형":
        left = random.randint(-5, -2)
        right = random.randint(1, 5)
        bottom = random.randint(-5, -2)
        top = random.randint(1, 5)
        points = [(left, bottom), (right, bottom), (right, top), (left, top)]
        hint = (
            "가로와 세로의 칸 수를 세어 보세요. "
            "직사각형의 넓이는 가로 × 세로예요."
        )
    elif shape_name == "평행사변형":
        left = random.randint(-4, -2)
        width = random.randint(3, 6)
        bottom = random.randint(-5, -2)
        top = random.randint(1, 5)
        slant = random.randint(-1, 1)
        points = [
            (left, bottom),
            (left + width, bottom),
            (left + width + slant, top),
            (left + slant, top),
        ]
        hint = (
            "밑변에 수직인 높이를 확인해 보세요. "
            "평행사변형의 넓이는 밑변 × 높이예요."
        )
    else:
        bottom_left = random.randint(-5, -3)
        bottom_width = random.choice([4, 6, 8])
        top_width = random.choice([2, 4, 6])
        top_left = random.randint(-5, 5 - top_width)
        bottom = random.randint(-5, -2)
        top = random.randint(1, 5)
        points = [
            (bottom_left, bottom),
            (bottom_left + bottom_width, bottom),
            (top_left + top_width, top),
            (top_left, top),
        ]
        hint = (
            "두 평행한 변의 길이와 그 사이의 수직 높이를 찾아보세요. "
            "사다리꼴의 넓이는 (윗변 + 아랫변) × 높이 ÷ 2예요."
        )
    return {"shape": shape_name, "points": points, "hint": hint}


def get_quiz_question(name, create_question):
    question_key = f"quiz_{name}_question"
    number_key = f"quiz_{name}_number"
    if question_key not in st.session_state:
        st.session_state[question_key] = create_question()
        st.session_state[number_key] = 0
    return st.session_state[question_key], st.session_state[number_key]


def advance_quiz(name, create_question):
    question_key = f"quiz_{name}_question"
    number_key = f"quiz_{name}_number"
    status_key = f"quiz_{name}_correct"
    current_question = st.session_state[question_key]
    next_question = create_question()
    while next_question == current_question:
        next_question = create_question()
    st.session_state[question_key] = next_question
    st.session_state[number_key] += 1
    st.session_state[status_key] = False
    st.rerun()


def show_quiz_feedback(name):
    if st.session_state.get(f"quiz_{name}_correct") is True:
        success_messages = {
            "symmetry": "정답이에요! 대칭축에서 같은 거리만큼 떨어져 있어요. 🎉",
            "copy": "정확하게 그렸어요! 꼭짓점의 순서와 위치가 모두 같아요. 🌟",
            "area": "정답이에요! 도형을 나누어 넓이를 잘 구했어요. 🎉",
        }
        st.success(success_messages[name])
        if st.session_state.pop("quiz_balloons_pending", False):
            st.balloons()
        if st.button("다음 문제", type="primary", key=f"next_{name}"):
            create_question = {
                "symmetry": new_symmetry_question,
                "copy": new_copy_question,
                "area": new_area_question,
            }[name]
            advance_quiz(name, create_question)
    elif st.session_state.get(f"quiz_{name}_correct") is False:
        retry_messages = {
            "symmetry": "아직 조금 달라요. 각 꼭짓점의 높이와 대칭축까지의 거리를 다시 확인해 보세요.",
            "copy": "아직 달라요. 각 꼭짓점의 위치와 순서를 다시 비교해 보세요.",
            "area": "다시 세어 볼까요? 가로·세로로 잘라 넓이를 더해 보세요.",
        }
        st.info(retry_messages[name])


def render_symmetry_quiz():
    st.subheader("🪞 대칭 도형 완성하기")
    st.write("주어진 도형을 대칭축의 반대편에 똑같이 그려 보세요.")
    original, question_number = get_quiz_question(
        "symmetry", new_symmetry_question
    )
    reflected = [(-x, y) for x, y in original]
    left, right = st.columns([1, 1.1])
    with left:
        components.html(
            draw_grid(original, axis="vertical", label="주어진 도형"),
            height=480,
            scrolling=False,
        )
        st.caption("왼쪽 도형의 각 꼭짓점과 대칭축까지의 거리를 살펴보세요.")
    with right:
        st.markdown("**오른쪽 격자에서 꼭짓점을 움직여 대칭 도형을 완성해 보세요.**")
        answer = draggable_polygon(
            "내 답안",
            [(1, -2), (4, -2), (4, 2), (2, 2)],
            key_prefix=f"quiz_symmetry_{question_number}",
            axis="vertical",
            reset_label="답안 초기화",
        )
    if st.button("대칭 확인하기", type="primary", key="check_symmetry"):
        if sorted(answer) == sorted(reflected):
            st.session_state["quiz_symmetry_correct"] = True
            st.session_state["quiz_balloons_pending"] = True
        else:
            st.session_state["quiz_symmetry_correct"] = False
        complete_mission("mission_quiz_attempted")
    show_quiz_feedback("symmetry")


def render_copy_quiz():
    st.subheader("✏️ 똑같이 그려보기")
    st.write("왼쪽 도형을 모눈 칸 수와 꼭짓점 위치까지 똑같이 따라 그려 보세요.")
    target, question_number = get_quiz_question("copy", new_copy_question)
    left, right = st.columns(2)
    with left:
        components.html(
            draw_grid(target, label="따라 그릴 도형"),
            height=480,
            scrolling=False,
        )
    with right:
        st.markdown("**격자 위 꼭짓점을 움직여 똑같이 그려 보세요.**")
        answer = draggable_polygon(
            "내 답안",
            [(-3, -2), (2, -2), (2, 2), (-3, 2)],
            key_prefix=f"quiz_copy_{question_number}",
            reset_label="답안 초기화",
        )
    if st.button("그림 확인하기", type="primary", key="check_copy"):
        if answer == target:
            st.session_state["quiz_copy_correct"] = True
            st.session_state["quiz_balloons_pending"] = True
        else:
            st.session_state["quiz_copy_correct"] = False
        complete_mission("mission_quiz_attempted")
    show_quiz_feedback("copy")


def render_area_quiz():
    st.subheader("🧠 넓이 맞히기")
    st.write("격자의 한 칸은 1㎠예요. 도형의 넓이를 구해 보세요.")
    question, question_number = get_quiz_question("area", new_area_question)
    if not isinstance(question, dict):
        question = new_area_question()
        st.session_state["quiz_area_question"] = question
        st.session_state["quiz_area_correct"] = False
    target = question["points"]
    left, right = st.columns([1, 1])
    with left:
        components.html(
            draw_grid(target, label="넓이를 구해 보세요"),
            height=480,
            scrolling=False,
        )
    with right:
        st.markdown(
            f'<div class="card"><h3>{question["shape"]}의 넓이는 몇 ㎠일까요?</h3>'
            '<p>도형의 종류를 확인하고 필요한 길이를 찾아보세요.</p></div>',
            unsafe_allow_html=True,
        )
        answer = st.number_input("넓이 (㎠)", min_value=0, max_value=144, step=1,
                                 key=f"area_answer_{question_number}")
        if st.button("정답 확인하기", type="primary", key="check_area"):
            if answer == polygon_area(target):
                st.session_state["quiz_area_correct"] = True
                st.session_state["quiz_balloons_pending"] = True
            else:
                st.session_state["quiz_area_correct"] = False
            complete_mission("mission_quiz_attempted")
        show_quiz_feedback("area")
    st.caption(f"힌트: {question['hint']}")


def render_quiz(focus_mission=None):
    st.markdown(
        '<div class="hero"><div class="eyebrow">02 · QUICK QUIZ</div>'
        '<h1>배운 내용을 퀴즈로 확인해요</h1>'
        '<p>대칭을 완성하거나, 도형을 따라 그리고, 넓이를 구해 보세요.</p></div>',
        unsafe_allow_html=True,
    )
    if focus_mission == "quiz":
        st.info("미션 단계: 퀴즈를 풀고 ‘정답 확인하기’를 눌러 도전해 보세요.")
    quiz = st.radio(
        "퀴즈 선택",
        ["대칭 도형 완성", "똑같이 그려보기", "넓이 맞히기"],
        horizontal=True,
        label_visibility="collapsed",
        key="quiz_selection",
    )
    st.divider()
    if quiz == "대칭 도형 완성":
        render_symmetry_quiz()
    elif quiz == "똑같이 그려보기":
        render_copy_quiz()
    else:
        render_area_quiz()


def navigate_to_mission(destination, focus_mission):
    st.session_state["page"] = destination
    st.session_state["focus_mission"] = focus_mission


with st.sidebar:
    st.markdown("## 📐 도형 탐험대")
    st.caption("넓이와 대칭을 재미있게!")
    page = st.radio(
        "학습 메뉴",
        ["도형 연습", "퀴즈 풀기"],
        label_visibility="collapsed",
        key="page",
    )
    st.divider()
    st.markdown("### 오늘의 미션")
    missions = [
        ("mission_vertex_moved", "1. 꼭짓점을 움직여 보기", "도형 연습", "vertex"),
        ("mission_shape_cut", "2. 도형 잘라보기", "도형 연습", "cut"),
        ("mission_shape_attached", "3. 도형 붙여보기", "도형 연습", "attach"),
        ("mission_quiz_attempted", "4. 퀴즈에 도전하기", "퀴즈 풀기", "quiz"),
    ]
    completed_missions = sum(
        bool(st.session_state.get(key, False)) for key, _, _, _ in missions
    )
    st.caption(f"오늘의 미션 {completed_missions}/{len(missions)} 완료")
    st.progress(completed_missions / len(missions))
    for mission_key, label, destination, focus in missions:
        if st.session_state.get(mission_key, False):
            st.markdown(f"✅ {label}")
        else:
            st.button(
                f"➡️ {label}",
                key=f"open_{mission_key}",
                use_container_width=True,
                on_click=navigate_to_mission,
                args=(destination, focus),
            )
    st.caption("격자 한 칸 = 1 cm × 1 cm")

focus_mission = st.session_state.pop("focus_mission", None)
if page == "도형 연습":
    render_practice(focus_mission)
else:
    render_quiz(focus_mission)
