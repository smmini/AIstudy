# 컴퓨터 과학으로 본 AI 기술의 진화와 계보

> **💡 가이드:** 이 마크다운 문서는 Google Colab에서 직접 텍스트 셀과 코드 셀로 분리하여 사용할 수 있도록 구성되었습니다. 각 `Section`은 텍스트 셀에, `Code Example`은 코드 셀에 붙여넣어 실습 및 강의 자료로 활용해 보세요.

---

## Section 1: AI의 태동 (1950년대) - 기초 개념과 이론의 등장

> **💡 핵심 요약:<b> AI 개념의 태동기로서 기계가 지능을 가질 수 있는가에 대한 철학적·수학적 논의의 시작. 앨런 튜링의 모방 게임(튜링 테스트)과 머신러닝의 이론적 모태인 '어린아이 기계', 그리고 학문으로서의 AI가 탄생한 다트머스 회의를 중심으로 기틀이 마련됨.

### 📌 주요 역사적 이정표 및 개념 요약
| 구분 | 핵심 내용 | 역사적 의의 | 관련 인물/사건 |
| :--- | :--- | :--- | :--- |
| </b>튜링 테스트<b> | 질문자가 보지 못하는 상태에서 인간/기계와 텍스트로 대화하여 분별 불가성 측정 | 지능의 기준을 철학적 정의가 아닌 행동주의적 평가로 치환 | 앨런 튜링 (1950년) |
| </b>어린아이 기계<b> | 백지상태의 단순한 기계에서 경험(상벌)을 통해 복잡한 지능으로 발전 | 지도 학습 및 강화 학습 등 현대 기계 학습 아키텍처의 이론적 모태 | 앨런 튜링 (1950년) |
| </b>다트머스 회의** | "인공지능(Artificial Intelligence)" 용어의 공식 사용 및 연구 아젠다 수립 | 학문 분야로서의 공식 출범 및 뇌/신경망 연산 연구 로드맵 구상 | 존 매카시, 마빈 민스키 등 (1956년) |

* **1.1 튜링 테스트와 디지털 컴퓨터:**
  * **개념 및 등장 배경:** 앨런 튜링은 1950년 논문 <i>"Computing Machinery and Intelligence"</i>에서 "기계가 생각할 수 있는가?"라는 모호한 질문 대신, 질문자가 텍스트 대화만으로 상대가 인간인지 기계인지 구별해내는 <b>모방 게임(Imitation Game)</b>을 지능의 판별 기준으로 제안함.
  * **이론적 한계:** 튜링 테스트는 지능의 본질적인 이해나 의식의 유무보다는 겉으로 드러나는 행동주의적 모방에 치우쳐 있어, 훗날 '존 설의 중국어 방(Chinese Room)'과 같은 논리적 비판을 마주하게 됨.
* **1.2 '어린아이 기계 (Child Machine)'의 제안:**
  * **개념 및 등장 배경:<b> 완벽히 성숙한 인간의 두뇌를 기계에 직접 프로그래밍하여 이식하려는 시도는 극도로 어렵다고 봄. 그 대안으로 튜링은 아직 교육받지 않은 백지상태의 </b>어린아이 기계(Child Machine)**를 만들고, 외부로부터 적절한 보상(Reward)과 징계(Punishment)를 가해 학습을 유도하는 방식을 고안함.
  * **현대 학습 기법과의 연결:** 이는 현대 기계 학습의 핵심인 손실 함수(Loss Function) 최적화 및 강화 학습(Reinforcement Learning)의 시행착오(Trial and Error) 기반 학습 방식과 이론적으로 직결됨.
* **1.3 다트머스 회의와 인공지능 학문의 탄생:**
  * **개념 및 등장 배경:** 1956년 여름, 존 매카시(John McCarthy), 마빈 민스키(Marvin Minsky), 클로드 섀넌(Claude Shannon) 등 수학자 및 컴퓨터 과학자들이 다트머스 대학에 모여 공동 연구 세미나를 개최하며 <b>"인공지능(Artificial Intelligence, AI)"</b>이라는 용어를 공식적으로 명명하고 독자적인 학문 분야로 출범시킴.
  * **인공 신경망의 상상:** 이 회의에서는 가상의 뉴런들이 그물망 형태로 연결되어 스스로 패턴을 추출하는 구조에 대한 수학적 상상이 논의되었으며, 이는 1943년 매컬러-피츠(McCulloch-Pitts) 뉴런 모델의 수학적 연구 성과를 기계적으로 실현하고자 하는 움직임으로 이어짐.


```python
# [Code Example] 튜링 테스트 모방 (시각적으로 구현된 대화형 인터페이스)
import ipywidgets as widgets
from IPython.display import display, HTML

# 챗봇 응답 로직


def simple_chatbot(user_input):
    rules = {
        "안녕": "안녕하세요! 저는 1950년대 튜링의 대화식 모방 게임 테스트를 모방한 챗봇입니다.",
        "이름": "저는 특별한 이름은 없습니다. 질문자께서 제 지능을 판단해보세요.",
        "생각": "기계가 정말 생각할 수 있을까요? 튜링은 외부 행동(대화)으로 이를 증명할 수 있다고 믿었습니다.",
        "튜링": "앨런 튜링은 1950년 논문에서 컴퓨터가 인간 질문자를 성공적으로 속일 수 있다면 지능을 가졌다고 볼 수 있다고 제안했습니다."
    }
    for key in rules:
        if key in user_input:
            return rules[key]
    return "이해하기 어려운 입력입니다. 다른 키워드로 대화해 보세요! (추천 키워드: 안녕, 이름, 생각, 튜링)"


# 대화 기록 상태 저장
chat_history = []

# HTML/CSS 기반 말풍선 렌더링 함수


def render_chat():
    html_content = """
    <div style="font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; max-width: 500px; margin: 10px auto; border: 1px solid #e2e8f0; border-radius: 16px; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1); overflow: hidden; background-color: #ffffff;">
        <!-- 상단 헤더 디자인 -->
        <div style="background: linear-gradient(135deg, #3b82f6, #8b5cf6); color: white; padding: 16px; font-weight: 600; text-align: center; font-size: 1.15em;">
            💬 Turing Test Imitation Game Chatbot
        </div>
        <!-- 대화 영역 -->
        <div style="padding: 20px; height: 320px; overflow-y: auto; background-color: #f8fafc; display: flex; flex-direction: column; gap: 12px; border-bottom: 1px solid #f1f5f9;">
    """

    if not chat_history:
        html_content += """
        <div style="align-self: center; background-color: #eff6ff; color: #1e40af; padding: 12px 16px; border-radius: 12px; font-size: 0.9em; margin: 60px auto; text-align: center; line-height: 1.5; border: 1px dashed #bfdbfe;">
            <strong>대화를 시작해보세요!</strong><br>
            아래 입력창에 텍스트를 적고 엔터 또는 전송을 클릭하세요.<br>
            <span style="font-size: 0.85em; color: #64748b;">(예시 키워드: 안녕, 이름, 생각, 튜링)</span>
        </div>
        """
    else:
        for sender, msg in chat_history:
            if sender == "user":
                html_content += f"""
                <div style="align-self: flex-end; background-color: #2563eb; color: white; padding: 10px 14px; border-radius: 16px 16px 4px 16px; max-width: 75%; font-size: 0.9em; box-shadow: 0 2px 4px rgba(37, 99, 235, 0.2); word-break: break-all;">
                    {msg}
                </div>
                """
            else:
                html_content += f"""
                <div style="align-self: flex-start; background-color: #f1f5f9; color: #1e293b; padding: 10px 14px; border-radius: 16px 16px 16px 4px; max-width: 75%; font-size: 0.9em; border: 1px solid #e2e8f0; word-break: break-all;">
                    {msg}
                </div>
                """

    html_content += """
        </div>
    </div>
    """
    return HTML(html_content)


# ipywidgets 위젯 요소 선언
output_area = widgets.Output()
input_box = widgets.Text(
    placeholder="여기에 질문을 입력하세요 (예: 안녕)",
    layout=widgets.Layout(
        width='78%'))
send_button = widgets.Button(
    description="보내기",
    button_style='info',
    layout=widgets.Layout(
        width='20%'))

# 전송 이벤트 핸들러


def handle_send(sender):
    user_text = input_box.value.strip()
    if not user_text:
        return
    chat_history.append(("user", user_text))
    bot_response = simple_chatbot(user_text)
    chat_history.append(("bot", bot_response))

    input_box.value = ""
    with output_area:
        output_area.clear_output(wait=True)
        display(render_chat())


send_button.on_click(handle_send)
input_box.on_submit(handle_send)

# 화면 렌더링
with output_area:
    display(render_chat())

display(output_area)
display(widgets.HBox([input_box, send_button], layout=widgets.Layout(
    justify_content='center', margin='10px 0')))
```


---

## Section 2: 예측의 진화와 고전적 휴리스틱 (1950~1960년대)

> **💡 핵심 요약:** 완전 탐색이 불가능한 조합 폭발 문제를 극복하기 위해 인간의 경험적 법칙을 평가 함수로 구현한 휴리스틱 탐색 이론과, 단순 규칙 데이터 처리에서 고전적 통계 예측으로 발전해 가는 흐름을 분석함.

* **2.1 초기 데이터 처리에서 통계적 예측으로의 진화:**
  * **서술적 분석과 규칙 기반 처리:** 초기 AI는 정해진 규칙(if-else)에 따른 서술형 데이터 분석에 그쳐 자율 학습이 부재했음.
  * **통계적 회귀 모델의 도입:** 이후 데이터 간의 상관관계를 OLS(최소자승법)나 초기 경사하강법으로 최적화하는 선형 회귀가 연구되며 예측의 기틀을 다짐.
* **2.2 조합 폭발(Combinatorial Explosion)과 휴리스틱의 필요성:**
  * **조합 폭발 문제:** 게임의 상태나 경로 찾기 등에서 탐색해야 할 선택지가 기하급수적으로 늘어나 기계의 하드웨어 한계를 넘어서는 현상.
  * **휴리스틱(Heuristics):** 완벽한 해 대신, 인간의 경험 법칙을 수학적 평가 함수(Evaluation Function)로 구현하여 가장 유망한 경로만 효율적으로 탐색하는 방식.
* **2.3 미니맥스(Minimax)와 알파-베타 가지치기(Alpha-Beta Pruning):**
  * **미니맥스 의사결정:** 체스나 틱택토 같은 2인 제로섬 게임에서 자신에게는 최대 이익, 상대에게는 최소 이익을 가정하고 모든 노드를 역추적하는 알고리즘.
  * **알파-베타 가지치기:** 탐색할 필요가 없는 상태 트리의 분기를 수학적으로 검출하여 잘라냄으로써 계산 복잡도를 혁신적으로 낮춘 기법. 단, 여전히 사람이 설계한 평가 함수(Hand-crafted Heuristics)에 전적으로 의존하는 일반화 성능의 한계가 존재함.

```python
# [Code Example] 미니맥스(Minimax) 탐색 알고리즘 탑재 틱택토 게임 및 실시간 탐색 로그
import ipywidgets as widgets
from IPython.display import display, HTML
import math

# 게임 상태 정의 (0: 빈칸, 1: 플레이어 O, -1: AI X)
board = [0] * 9
game_over = False

# 미니맥스 알고리즘 (알파-베타 가지치기 추가 버전)


def minimax(depth, is_maximizing, alpha, beta):
    score = evaluate_board()
    if score == 10:
        return score - depth
    if score == -10:
        return score + depth
    if not any(x == 0 for x in board):
        return 0

    if is_maximizing:
        best = -math.inf
        for i in range(9):
            if board[i] == 0:
                board[i] = 1
                val = minimax(depth + 1, False, alpha, beta)
                board[i] = 0
                best = max(best, val)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == 0:
                board[i] = -1
                val = minimax(depth + 1, True, alpha, beta)
                board[i] = 0
                best = min(best, val)
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


def evaluate_board():
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # 가로
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # 세로
        [0, 4, 8], [2, 4, 6]             # 대각선
    ]
    for p in win_patterns:
        s = board[p[0]] + board[p[1]] + board[p[2]]
        if s == 3:
            return 10    # 플레이어 O 승리
        if s == -3:
            return -10  # AI X 승리
    return 0


def find_best_move():
    best_val = math.inf
    best_move = -1
    search_logs = []

    search_logs.append("🔍 [AI 연산 시작] 전체 의사결정 트리 실시간 분기 탐색 중...")

    for i in range(9):
        if board[i] == 0:
            board[i] = -1
            move_val = minimax(0, True, -math.inf, math.inf)
            board[i] = 0
            search_logs.append(f"└─ 칸 {i} 탐색: 예상 결과 점수 = {move_val}")

            if move_val < best_val:
                best_val = move_val
                best_move = i

    search_logs.append(
        f"🎯 [최적 수 선정] 계산 완료! 가장 유리한 위치: 칸 {best_move} (예상 점수 {best_val})")
    return best_move, search_logs


# UI 컴포넌트 선언
log_output = widgets.Output()
status_output = widgets.Output()

buttons = []
for idx in range(9):
    btn = widgets.Button(
        description="",
        layout=widgets.Layout(
            width='80px',
            height='80px',
            margin='4px'))
    btn.style.font_weight = 'bold'
    buttons.append(btn)

grid_layout = widgets.GridBox(
    buttons,
    layout=widgets.Layout(
        grid_template_columns='repeat(3, 85px)',
        justify_items='center',
        justify_content='center',
        margin='10px auto'
    )
)


def update_ui_states():
    for i in range(9):
        if board[i] == 1:
            buttons[i].description = "O"
            buttons[i].button_style = "info"
            buttons[i].disabled = True
        elif board[i] == -1:
            buttons[i].description = "X"
            buttons[i].button_style = "danger"
            buttons[i].disabled = True
        else:
            buttons[i].description = ""
            buttons[i].button_style = ""
            buttons[i].disabled = game_over


def check_game_end():
    global game_over
    score = evaluate_board()
    if score == 10:
        with status_output:
            status_output.clear_output(wait=True)
            display(HTML("<div style='background-color: #dbeafe; color: #1e40af; padding: 12px; border-radius: 8px; text-align: center; font-weight: bold;'>🎉 플레이어(O)의 승리!</div>"))
        game_over = True
        update_ui_states()
        return True
    if score == -10:
        with status_output:
            status_output.clear_output(wait=True)
            display(HTML("<div style='background-color: #fee2e2; color: #991b1b; padding: 12px; border-radius: 8px; text-align: center; font-weight: bold;'>🤖 AI(X)의 승리! (미니맥스 알고리즘 승)</div>"))
        game_over = True
        update_ui_states()
        return True
    if not any(x == 0 for x in board):
        with status_output:
            status_output.clear_output(wait=True)
            display(HTML("<div style='background-color: #f1f5f9; color: #334155; padding: 12px; border-radius: 8px; text-align: center; font-weight: bold;'>🤝 비겼습니다! (무승부)</div>"))
        game_over = True
        update_ui_states()
        return True
    return False


def make_ai_move():
    if game_over:
        return

    with status_output:
        status_output.clear_output(wait=True)
        display(HTML(
            "<div style='color: #64748b; font-style: italic; text-align: center;'>🤖 AI가 탐색 공간의 최적 수 계산 중...</div>"))

    ai_pos, logs = find_best_move()
    if ai_pos != -1:
        board[ai_pos] = -1

    with log_output:
        log_output.clear_output(wait=True)
        log_html = """
        <div style="font-family: monospace; font-size: 0.82em; background-color: #1e293b; color: #e2e8f0; padding: 12px 16px; border-radius: 8px; max-height: 160px; overflow-y: auto; line-height: 1.5; box-shadow: inset 0 2px 4px rgba(0,0,0,0.5);">
        """
        for log in logs:
            log_html += f"<div>{log}</div>"
        log_html += "</div>"
        display(HTML(log_html))

    update_ui_states()
    if not check_game_end():
        with status_output:
            status_output.clear_output(wait=True)
            display(
                HTML("<div style='color: #1e3a8a; text-align: center; font-weight: 600;'>🟢 플레이어 차례입니다. 빈칸을 클릭하세요.</div>"))


def make_click_handler(index):
    def on_click(b):
        global game_over
        if board[index] != 0 or game_over:
            return
        board[index] = 1
        update_ui_states()
        if check_game_end():
            return
        make_ai_move()
    return on_click


for idx in range(9):
    buttons[idx].on_click(make_click_handler(idx))

reset_btn = widgets.Button(
    description="게임 초기화",
    button_style='warning',
    icon='refresh',
    layout=widgets.Layout(
        margin='15px auto'))


def on_reset_click(b):
    global board, game_over
    board = [0] * 9
    game_over = False
    update_ui_states()
    with status_output:
        status_output.clear_output(wait=True)
        display(HTML(
            "<div style='color: #1e3a8a; text-align: center; font-weight: 600;'>🟢 플레이어 차례입니다. 빈칸을 클릭하세요.</div>"))
    with log_output:
        log_output.clear_output(wait=True)
        display(HTML("<div style='color: #64748b; font-size: 0.85em; text-align: center; border: 1px dashed #cbd5e1; padding: 15px; border-radius: 8px;'>AI 탐색 로그가 여기에 출력됩니다.</div>"))


reset_btn.on_click(on_reset_click)

update_ui_states()
with status_output:
    status_output.clear_output()
    display(HTML("<div style='color: #1e3a8a; text-align: center; font-weight: 600;'>🟢 플레이어 차례입니다. 빈칸을 클릭하세요. (O: 플레이어, X: AI)</div>"))
with log_output:
    log_output.clear_output()
    display(HTML("<div style='color: #64748b; font-size: 0.85em; text-align: center; border: 1px dashed #cbd5e1; padding: 15px; border-radius: 8px;'>AI 탐색 로그가 여기에 출력됩니다.</div>"))

display(HTML("<h4 style='color: #1e3a8a; margin-bottom: 5px;'>🎮 미니맥스 휴리스틱 틱택토 게임</h4>"))
display(grid_layout)
display(status_output)
display(log_output)
display(
    widgets.HBox(
        [reset_btn],
        layout=widgets.Layout(
            justify_content='center')))
```

---

## Section 3: 기호주의 AI와 지식 기반 전문가 시스템 (1970~1980년대)

> **💡 핵심 요약:** 인간 전문가의 지식을 컴퓨터가 이해할 수 있는 기호와 규칙으로 부호화하여 문제를 해결하는 기호주의 패러다임. 의료 진단 등 특정 기술 분야에서 눈부신 성과를 냈으나, 지식 공학의 병목과 상식 부재, 프레임 문제 등의 딜레마로 한계를 드러냄.

* **3.1 물리적 기호 시스템 가설과 지식 표현:**
  * **기호주의(Symbolic AI):** 인간의 지능이 기호(Symbol)를 논리 규칙으로 조작하는 연산 과정과 같다는 가설. 세상의 지식을 1차 술어 논리나 규칙, 시맨틱 웹 등의 온톨로지(Ontology) 형태로 부호화함.
  * **아키텍처 설계:<b> 시스템 내부를 전문가의 규칙을 담은 </b>지식 베이스(Knowledge Base)<b>와, 이를 가공하여 논리적 결론을 도출하는 </b>추론 엔진(Inference Engine)**으로 분리하여 구현함.
* **3.2 추론 엔진의 작동 방식 및 전문가 시스템:**
  * **전방향(Forward Chaining) 및 역방향(Backward Chaining) 추론:** 주어진 사실로부터 규칙을 대조해 결론을 유도하거나(전방향), 목표 가설을 설정한 뒤 이를 증명하기 위한 전제 조건들을 역으로 추적함(역방향).
  * **대표적 성과:** 의료 진단 보조 시스템인 <b>MYCIN</b>처럼, 특정 협소한 전문 분야(Narrow Domain)에서 명확한 인과관계 추론 경로를 제공하며 실제 전문가 수준의 성능을 입증함.
* **3.3 지식 공학의 병목과 근본적 CS 딜레마:**
  * **지식 공학의 병목:** 인간의 지식을 일일이 IF-THEN 규칙으로 정제하여 기계에 코딩하는 과정의 한계와 비효율성.
  * **프레임 문제(Frame Problem):** 새로운 행동을 취할 때 세상의 어떤 정보가 변하고 변하지 않는지를 컴퓨터가 전부 연산하려다 과부하에 걸리는 문제.
  * **심볼 그라운딩 문제(Symbol Grounding Problem):** 컴퓨터 내부의 기호들이 실제 물리 세계의 실체나 감각적 의미에 링크(Grounding)되지 않아, 단어의 피상적인 대조에 그쳐 모순에 취약하다는 문제 (예: 모든 상식을 기록하려다 좌절한 Cyc 프로젝트).

```python
# [Code Example] 전문가 시스템 기반 의료 진단 (MYCIN 모방 인터랙티브 대시보드)
import ipywidgets as widgets
from IPython.display import display, HTML
import time

# 지식 베이스 정의 (규칙과 진단 결과, 처방안)
rules = [
    {
        "conditions": {"발열", "기침", "인후통"},
        "diagnosis": "급성 상기도 감염 (감기)",
        "prescription": "충분한 휴식, 수분 섭취 및 필요 시 해열진통제 복용을 권장합니다.",
        "severity": "mild"
    },
    {
        "conditions": {"고열", "기침", "근육통", "오한"},
        "diagnosis": "인플루엔자 (독감)",
        "prescription": "유전자 검사 또는 신속항원검사를 권장하며, 필요 시 타미플루 등 항바이러스제 처방이 필요합니다.",
        "severity": "moderate"
    },
    {
        "conditions": {"복통", "구토", "설사"},
        "diagnosis": "급성 위장염 (식중독)",
        "prescription": "탈수 예방을 위한 이온음료 섭취와 자극적인 음식을 피하고 증상 지속 시 내과 방문을 권장합니다.",
        "severity": "moderate"
    },
    {
        "conditions": {"복통", "고열", "우하복부 압통"},
        "diagnosis": "급성 맹장염 (충수염 의심)",
        "prescription": "복부 초음파 또는 CT 촬영이 시급하며, 수술적 치료가 필요할 수 있으니 즉시 응급실 방문을 권장합니다.",
        "severity": "critical"
    }
]

# 추론 엔진 로직 (Forward Chaining 모방)


def infer_diagnosis(symptoms):
    steps = []
    steps.append(
        f"🔍 [1단계] 감지된 증상 분석: {
            ', '.join(symptoms) if symptoms else '없음'}")

    if not symptoms:
        return None, steps, "증상이 선택되지 않았습니다."

    matched_rules = []
    for i, r in enumerate(rules):
        conds = r["conditions"]
        intersection = conds.intersection(symptoms)
        match_ratio = len(intersection) / len(conds)
        steps.append(
            f"⚙️ [추론 진행] 규칙 {
                i+1} 검사 ({
                ', '.join(conds)}): 일치 항목 {
                len(intersection)}/{
                    len(conds)} (일치율 {
                        match_ratio*100:.0f}%)")
        if match_ratio >= 0.6:  # 60% 이상 일치 시 후보군 등록
            matched_rules.append((r, match_ratio))

    if not matched_rules:
        steps.append("❌ [결론] 지식 베이스 내에서 일치하는 규칙을 찾지 못했습니다.")
        return None, steps, "알 수 없는 증상군입니다. 일반 내원 진료를 권장합니다."

    # 일치율이 가장 높은 규칙 선택
    matched_rules.sort(key=lambda x: x[1], reverse=True)
    best_rule, ratio = matched_rules[0]
    steps.append(
        f"✅ [결론 도출] 가장 일치율이 높은 규칙 매칭 성공: '{
            best_rule['diagnosis']}' (일치율 {
            ratio*100:.0f}%)")
    return best_rule, steps, None


# UI 상태 및 이벤트 처리
output_area = widgets.Output()

# 증상 체크박스 생성
symptom_options = [
    "발열",
    "고열",
    "기침",
    "인후통",
    "근육통",
    "오한",
    "복통",
    "구토",
    "설사",
    "우하복부 압통"]
checkboxes = [
    widgets.Checkbox(
        value=False,
        description=s,
        layout=widgets.Layout(
            width='auto',
            margin='2px 10px')) for s in symptom_options]

# 체크박스 그리드 배치
checkbox_grid = widgets.GridBox(
    checkboxes,
    layout=widgets.Layout(
        grid_template_columns="repeat(3, minmax(100px, 1fr))",
        width='100%',
        margin='10px 0'
    )
)

diagnose_btn = widgets.Button(
    description="전문가 시스템 추론 실행",
    button_style='primary',
    icon='search',
    layout=widgets.Layout(width='250px', height='40px', margin='10px auto')
)


def on_diagnose_click(b):
    selected_symptoms = {cb.description for cb in checkboxes if cb.value}

    with output_area:
        output_area.clear_output(wait=True)

        # 추론 과정 로딩 연출
        display(HTML("<div>⏳ <strong>전문가 시스템 지식베이스 탐색 중...</strong></div>"))
        time.sleep(0.5)

        best_rule, steps, err_msg = infer_diagnosis(selected_symptoms)

        # HTML 렌더링 구성
        html_str = """
        <div style="font-family: 'Segoe UI', Roboto, sans-serif; max-width: 600px; margin: 15px 0; border: 1px solid #e2e8f0; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
            <div style="background-color: #1e293b; color: white; padding: 12px 16px; font-weight: 600;">
                🧠 MYCIN Inference Engine - 추론 추적 로그
            </div>
            <div style="background-color: #f8fafc; padding: 16px; font-family: monospace; font-size: 0.85em; line-height: 1.6; border-bottom: 1px solid #e2e8f0; max-height: 200px; overflow-y: auto;">
        """
        for step in steps:
            html_str += f"<div style='margin-bottom: 6px;'>{step}</div>"
        html_str += "</div>"

        # 진단 결과 카드 구성
        if best_rule:
            sev_colors = {
                "mild": {"bg": "#f0fdf4", "border": "#bbf7d0", "text": "#166534", "badge": "#22c55e"},
                "moderate": {"bg": "#fffbeb", "border": "#fde68a", "text": "#92400e", "badge": "#f59e0b"},
                "critical": {"bg": "#fef2f2", "border": "#fecaca", "text": "#991b1b", "badge": "#ef4444"}
            }
            c = sev_colors[best_rule["severity"]]

            html_str += f"""
            <div style="background-color: {c['bg']}; border-left: 5px solid {c['badge']}; padding: 20px; color: {c['text']};">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <h4 style="margin: 0; font-size: 1.2em; font-weight: 700;">🏥 {best_rule['diagnosis']}</h4>
                    <span style="background-color: {c['badge']}; color: white; font-size: 0.75em; padding: 2px 8px; border-radius: 9999px; font-weight: bold;">
                        {best_rule['severity'].upper()}
                    </span>
                </div>
                <p style="margin: 0 0 8px 0; font-size: 0.95em; line-height: 1.5;"><strong>추천 처방:</strong> {best_rule['prescription']}</p>
                <div style="font-size: 0.8em; color: #64748b; margin-top: 12px; border-top: 1px solid {c['border']}; padding-top: 8px;">
                    * 본 진단은 기호주의 AI(규칙 기반 전문가 시스템) 규칙 대조를 통한 간이 모의 결과입니다.
                </div>
            </div>
            """
        else:
            html_str += f"""
            <div style="background-color: #f1f5f9; border-left: 5px solid #64748b; padding: 20px; color: #334155;">
                <h4 style="margin: 0 0 8px 0; font-size: 1.1em; font-weight: 700;">⚠️ 진단 불가</h4>
                <p style="margin: 0; font-size: 0.95em;">{err_msg}</p>
            </div>
            """

        html_str += "</div>"
        display(HTML(html_str))


diagnose_btn.on_click(on_diagnose_click)

# 출력
display(HTML("<h4 style='color: #1e3a8a; margin-bottom: 5px;'>🩺 전문가 진단 테스트 (증상을 여러 개 선택해 보세요)</h4>"))
display(checkbox_grid)
display(
    widgets.HBox(
        [diagnose_btn],
        layout=widgets.Layout(
            justify_content='center')))
display(output_area)
```

```python
# [Code Example] 동적 지식베이스와 연역 추론 엔진 시뮬레이터 (온톨로지 체이닝 체커)
import ipywidgets as widgets
from IPython.display import display, HTML
import time

# 지식 베이스 사전 초기화 (A -> B 관계, IF A THEN B)
knowledge_rules = {
    "소크라테스": {"인간"},
    "인간": {"필멸자"},
    "필멸자": {"죽음"},
    "새": {"날개", "깃털", "비행가능"},
    "펭귄": {"새", "수영가능"},
    "비행불가능": {"날수없음"}
}

# 예외/부정 규칙 등록 (펭귄은 비행가능하다는 상속은 예외 조건으로 모순 차단)
negations = {
    ("펭귄", "비행가능")
}

# 추론 함수 (DFS/BFS 기반 경로 체이닝 탐색)


def forward_chaining(start, target, path=None, visited=None):
    if path is None:
        path = [start]
    if visited is None:
        visited = set()
    if start == target:
        return path, True
    visited.add(start)

    if start in knowledge_rules:
        for parent in knowledge_rules[start]:
            if (path[0], parent) in negations:
                continue
            if parent not in visited:
                new_path, success = forward_chaining(
                    parent, target, path + [parent], visited)
                if success:
                    return new_path, True
    return path, False


# UI 요소 생성
rule_display = widgets.Output()
infer_output = widgets.Output()

subj_input = widgets.Text(
    placeholder="예: 소크라테스",
    description="주어(하위):",
    layout=widgets.Layout(
        width='45%'))
obj_input = widgets.Text(
    placeholder="예: 인간",
    description="속성(상위):",
    layout=widgets.Layout(
        width='45%'))
add_rule_btn = widgets.Button(
    description="규칙 추가",
    button_style='info',
    icon='plus',
    layout=widgets.Layout(
        width='90px'))

query_subj = widgets.Text(
    placeholder="예: 소크라테스",
    description="주어(A):",
    layout=widgets.Layout(
        width='45%'))
query_obj = widgets.Text(
    placeholder="예: 죽음",
    description="은(는) B인가?:",
    layout=widgets.Layout(
        width='45%'))
query_btn = widgets.Button(
    description="연역 추론 검증",
    button_style='primary',
    icon='cogs',
    layout=widgets.Layout(
        width='150px'))


def render_rules():
    with rule_display:
        rule_display.clear_output(wait=True)
        html_str = """
        <div style="font-family: sans-serif; background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; max-height: 180px; overflow-y: auto;">
            <strong style="color: #334155; font-size: 0.9em;">📚 현재 지식베이스 규칙 (IF A THEN B):</strong>
            <ul style="margin: 8px 0 0 0; padding-left: 20px; font-size: 0.85em; color: #475569; line-height: 1.5;">
        """
        for k, vals in knowledge_rules.items():
            for v in vals:
                is_neg = " (예외 모순 정의 존재)" if (k, v) in negations else ""
                html_str += f"<li><strong>{k}</strong> &rarr; <strong>{v}</strong>{is_neg}</li>"
        html_str += "</ul></div>"
        display(HTML(html_str))


def on_add_rule_click(b):
    s = subj_input.value.strip()
    o = obj_input.value.strip()
    if s and o:
        if s not in knowledge_rules:
            knowledge_rules[s] = set()
        knowledge_rules[s].add(o)
        subj_input.value = ""
        obj_input.value = ""
        render_rules()


add_rule_btn.on_click(on_add_rule_click)


def on_query_click(b):
    s = query_subj.value.strip()
    o = query_obj.value.strip()

    with infer_output:
        infer_output.clear_output(wait=True)
        if not s or not o:
            display(HTML("<div style='color: #ef4444;'>주어와 속성을 입력하세요.</div>"))
            return

        display(HTML("<div>🔄 추론 체인 탐색 중...</div>"))
        time.sleep(0.4)

        path, success = forward_chaining(s, o)
        chain_visual = " &rarr; ".join(
            [f"<span style='background-color:#e0f2fe; padding:2px 8px; border-radius:4px; font-weight:bold; color:#0369a1;'>{node}</span>" for node in path])

        if success:
            html_result = f"""
            <div style="font-family: sans-serif; border: 1px solid #bbf7d0; background-color: #f0fdf4; border-radius: 8px; padding: 15px; margin-top: 10px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);">
                <div style="color: #166534; font-weight: bold; font-size: 1.05em; display: flex; align-items: center; gap: 8px;">
                    ✅ 연역적 논리 추론 성공!
                </div>
                <div style="margin: 12px 0; font-size: 0.95em; color: #1e293b;">
                    <strong>추론 체인 경로:</strong> {chain_visual}
                </div>
                <div style="font-size: 0.9em; color: #15803d; line-height: 1.5;">
                    &bull; 지식 베이스의 사실들에 근거하여, <strong>"{s}"은(는) "{o}"이(가) 참(True)</strong>임이 연역적으로 증명되었습니다.
                </div>
            </div>
            """
        else:
            is_negated = False
            for step in path:
                if (s, o) in negations or (step, o) in negations:
                    is_negated = True
                    break

            if is_negated:
                html_result = f"""
                <div style="font-family: sans-serif; border: 1px solid #fca5a5; background-color: #fef2f2; border-radius: 8px; padding: 15px; margin-top: 10px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);">
                    <div style="color: #991b1b; font-weight: bold; font-size: 1.05em; display: flex; align-items: center; gap: 8px;">
                        🚫 논리적 모순 감지 (추론 차단)
                    </div>
                    <div style="margin: 12px 0; font-size: 0.95em; color: #1e293b;">
                        <strong>탐색 시도 경로:</strong> {chain_visual} &rarr; <span style='background-color:#fee2e2; padding:2px 8px; border-radius:4px; font-weight:bold; color:#b91c1c;'>{o} (차단됨)</span>
                    </div>
                    <div style="font-size: 0.9em; color: #b91c1c; line-height: 1.5;">
                        &bull; <strong>"{s}"은(는) "{o}"이(가) 될 수 없습니다.</strong> 지식 베이스 내 예외 차단 규칙에 의해 연역적 추론이 명시적으로 제한되었습니다.
                    </div>
                </div>
                """
            else:
                html_result = f"""
                <div style="font-family: sans-serif; border: 1px solid #cbd5e1; background-color: #f1f5f9; border-radius: 8px; padding: 15px; margin-top: 10px;">
                    <div style="color: #475569; font-weight: bold; font-size: 1.05em; display: flex; align-items: center; gap: 8px;">
                        ❓ 논리 규칙 단절 (증명 불가)
                    </div>
                    <div style="margin: 12px 0; font-size: 0.95em; color: #1e293b;">
                        <strong>탐색 실패 지점:</strong> {chain_visual} &slarr; (규칙 부재)
                    </div>
                    <div style="font-size: 0.9em; color: #475569; line-height: 1.5;">
                        &bull; 현재 지식 베이스상에서 <strong>"{s}"와(과) "{o}" 사이의 연결 고리를 도출할 수 없습니다.</strong> 규칙이 결여되었거나 상식 추론의 단절 한계에 도달했습니다.
                    </div>
                </div>
                """
        display(HTML(html_result))


query_btn.on_click(on_query_click)

display(HTML("<h4 style='color: #1e3a8a; margin-bottom: 5px;'>🌳 동적 연역 추론 엔진 시뮬레이터 (규칙을 추가하고 추론을 돌려보세요)</h4>"))
display(rule_display)
render_rules()

rule_inputs = widgets.HBox([subj_input,
                            obj_input,
                            add_rule_btn],
                           layout=widgets.Layout(align_items='center',
                                                 margin='10px 0'))
query_inputs = widgets.HBox([query_subj,
                             query_obj,
                             query_btn],
                            layout=widgets.Layout(align_items='center',
                                                  margin='10px 0'))

display(HTML("<strong style='font-size:0.85em; color:#475569;'>➕ 1. 새 논리 규칙 정의 (예: 그리스인 &rarr; 인간):</strong>"))
display(rule_inputs)
display(HTML("<strong style='font-size:0.85em; color:#475569;'>🔎 2. 지식 베이스 기반 연역 추론 검증 (예: 펭귄 &rarr; 비행가능):</strong>"))
display(query_inputs)
display(infer_output)
```

---

## Section 4: 전통적 기계 학습 (1) - 선형 및 로지스틱 회귀 (Linear & Logistic Regression)

> **💡 핵심 요약:** 데이터의 피처들을 선형적으로 결합하여 예측/분류를 수행하는 모델. 고전적 통계 기반의 빠르고 정량적인 예측을 가능하게 했으나, 데이터가 복잡한 비선형 관계를 가질 때 표현력의 큰 한계를 보임.

* **4.1 모델 개념 및 수학적 기반:**
  * **선형 회귀 (Linear Regression):** 종속 변수 $Y$와 독립 변수 $X$ 사이의 관계를 선형 결합($Y = wX + b$)으로 모델링하여 최적의 가중치($w$)와 편향($b$)을 학습.
  * **로지스틱 회귀 (Logistic Regression):** 선형 결합의 결과를 시그모이드(Sigmoid) 함수를 통해 $0$과 $1$ 사이의 확률 값으로 매핑하여 이진 분류를 수행.
* **4.2 이전 한계 극복:**
  * 수작업으로 지식과 규칙을 일일이 정의하던 전문가 시스템에서 벗어나, 데이터로부터 손실 함수(Loss Function)를 최소화(Minimization)하는 방향으로 계수를 자동 학습하는 최초의 기계 학습 패러다임 구현.
* **4.3 모델의 한계점:**
  * 입력 피처 간의 상호작용이 비선형적이거나 고차원 구조인 이미지, 자연어 등의 데이터 모델링 시 결정 경계가 단순하여 심각한 성능 저하(Underfitting) 발생.

```python
# [Code Example] 통계적 회귀 학습 및 실시간 예측 시뮬레이터
import ipywidgets as widgets
from IPython.display import display, HTML
import numpy as np

# 가상 훈련 데이터 정의
study_hours = np.array([1, 2, 3, 4, 6, 8, 10])
scores = np.array([15, 32, 45, 58, 75, 88, 98])

# 분석적 해(OLS)를 통해 선형 회귀 학습 (y = w * x + b)
x_mean = np.mean(study_hours)
y_mean = np.mean(scores)
w = np.sum((study_hours - x_mean) * (scores - y_mean)) / \
    np.sum((study_hours - x_mean) ** 2)
b = y_mean - w * x_mean


def predict(x):
    pred = w * x + b
    return min(max(pred, 0), 100)  # 점수 범위 [0, 100] 제한

# 시각화 함수: matplotlib 차트 생성 후 HTML base64 렌더링


def draw_regression_chart(target_x, target_y):
    import matplotlib.pyplot as plt
    import io
    import base64

    plt.figure(figsize=(6, 3.5))
    plt.style.use(
        'seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

    # 훈련 데이터 산점도
    plt.scatter(
        study_hours,
        scores,
        color='#2563eb',
        s=60,
        label='Training Data')

    # 회귀선 그리기
    line_x = np.linspace(0, 12, 100)
    line_y = [min(max(w * x + b, 0), 100) for x in line_x]
    plt.plot(
        line_x,
        line_y,
        color='#ef4444',
        linewidth=2,
        label='Linear Regression Line')

    # 예측 목표 포인트
    plt.scatter(
        [target_x],
        [target_y],
        color='#10b981',
        s=120,
        zorder=5,
        label='Your Prediction')
    plt.annotate(f"({target_x}h, {target_y:.1f}pts)",
                 xy=(target_x, target_y),
                 xytext=(
        target_x -
        2.5,
        target_y +
        8 if target_y < 80 else target_y -
        12),
        bbox=dict(
        boxstyle="round,pad=0.3",
        fc="#e0f2fe",
        ec="#0284c7",
        lw=1),
        weight='bold', fontsize=9)

    plt.title("Study Hours vs Exam Score Regression",
              fontsize=11, fontweight='bold', pad=10)
    plt.xlabel("Study Hours (X)", fontsize=9)
    plt.ylabel("Expected Score (Y)", fontsize=9)
    plt.xlim(0, 12)
    plt.ylim(0, 110)
    plt.legend(loc='lower right', fontsize=8)
    plt.tight_layout()

    # 이미지를 base64로 인코딩하여 HTML로 전달
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150)
    plt.close()
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    return f'<img src="data:image/png;base64,{img_str}" style="border-radius: 8px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); width: 100%; max-width: 500px;" />'


output_area = widgets.Output()
slider = widgets.FloatSlider(
    value=5.0,
    min=0.0,
    max=11.0,
    step=0.5,
    description='공부 시간(h):',
    continuous_update=True,
    style={'description_width': 'initial'},
    layout=widgets.Layout(width='80%')
)


def update_prediction(change):
    x = change['new']
    y_pred = predict(x)

    with output_area:
        output_area.clear_output(wait=True)
        chart_html = draw_regression_chart(x, y_pred)

        html_str = f"""
        <div style="font-family: 'Segoe UI', Roboto, sans-serif; display: flex; flex-direction: column; align-items: center; gap: 15px; max-width: 600px; margin: 10px 0; padding: 20px; border: 1px solid #e2e8f0; border-radius: 12px; background-color: #ffffff;">
            <div style="display: flex; gap: 20px; width: 100%; align-items: center; justify-content: space-between; border-bottom: 1px solid #f1f5f9; padding-bottom: 15px;">
                <div>
                    <span style="font-size: 0.85em; color: #64748b; font-weight: 600;">모델 추정 관계식</span>
                    <div style="font-family: monospace; font-size: 1.05em; color: #0f172a; margin-top: 4px;"><strong>Y = {w:.2f} * X + {b:.2f}</strong></div>
                </div>
                <div style="text-align: right;">
                    <span style="font-size: 0.85em; color: #64748b; font-weight: 600;">예측 예상 시험 점수</span>
                    <div style="font-size: 1.4em; color: #10b981; font-weight: 800; margin-top: 2px;">{y_pred:.1f} 점</div>
                </div>
            </div>
            {chart_html}
        </div>
        """
        display(HTML(html_str))


slider.observe(update_prediction, names='value')

# 초기 화면 출력
display(HTML("<h4 style='color: #1e3a8a;'>📉 통계적 예측기 (공부시간 슬라이더를 움직여 실시간 예측을 확인하세요)</h4>"))
display(slider)
display(output_area)
update_prediction({'new': slider.value})
```

---

## Section 5: 전통적 기계 학습 (2) - 의사결정 나무 및 랜덤 포레스트 (Decision Tree & Random Forest)

> **💡 핵심 요약:** 특정 기준에 따라 데이터 영역을 순차적으로 분할해 나가는 의사결정 나무와, 다수의 나무 모델을 앙상블하여 예측 일반화 성능을 획기적으로 향상시킨 랜덤 포레스트.

* **5.1 모델 개념 및 작동 원리:**
  * **의사결정 나무 (Decision Tree):** 데이터 피처들을 정보 획득량(Information Gain, 지니 불순도 등) 기준에 기초하여 나무 가지 형태로 순차 분할.
  * **랜덤 포레스트 (Random Forest):** 훈련 데이터에서 무작위 복원 추출(Bootstrap)을 한 뒤 다수의 트리 모델을 만들어 결합하는 배깅(Bagging) 기법의 앙상블 모델.
* **5.2 이전 한계 극복:**
  * 데이터 전처리가 극도로 용이하며, 선형 및 로지스틱 회귀가 포착하지 못하던 복잡한 비선형 관계를 유연한 다단계 분할을 통해 효율적으로 표현 가능.
* **5.3 모델의 한계점:**
  * 트리가 무제한으로 깊어질 경우 훈련 데이터에 심각하게 과적합(Overfitting)될 위험이 존재함. 그리드 형태가 아닌 연속된 이미지나 텍스트 데이터의 특징 벡터들을 고성능으로 표현하는 데 여전히 연산적 어려움이 있음.

```python
# [Code Example] 의사결정 나무 깊이에 따른 결정 경계 및 과적합 실시간 시뮬레이터
import ipywidgets as widgets
from IPython.display import display, HTML
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.tree import DecisionTreeClassifier
import io
import base64

# 비선형 Moons 데이터셋 생성
X_moons, y_moons = make_moons(n_samples=150, noise=0.25, random_state=42)


def draw_decision_boundary(max_depth):
    clf = DecisionTreeClassifier(max_depth=max_depth, random_state=42)
    clf.fit(X_moons, y_moons)

    x_min, x_max = X_moons[:, 0].min() - 0.5, X_moons[:, 0].max() + 0.5
    y_min, y_max = X_moons[:, 1].min() - 0.5, X_moons[:, 1].max() + 0.5
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.02),
                         np.arange(y_min, y_max, 0.02))

    Z = clf.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    plt.figure(figsize=(6, 4))
    plt.contourf(xx, yy, Z, alpha=0.3, cmap=plt.cm.coolwarm)

    scatter_0 = X_moons[y_moons == 0]
    scatter_1 = X_moons[y_moons == 1]
    plt.scatter(scatter_0[:, 0], scatter_0[:, 1],
                color='#ef4444', edgecolors='k', label='Class 0', s=40)
    plt.scatter(scatter_1[:, 0], scatter_1[:, 1],
                color='#3b82f6', edgecolors='k', label='Class 1', s=40)

    plt.title(
        f"Decision Tree Boundary (Max Depth: {max_depth})",
        fontsize=11,
        fontweight='bold',
        pad=10)
    plt.xlabel("Feature 1", fontsize=9)
    plt.ylabel("Feature 2", fontsize=9)
    plt.legend(loc="upper left", fontsize=8)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150)
    plt.close()
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    return f'<img src="data:image/png;base64,{img_str}" style="border-radius: 8px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); width: 100%; max-width: 480px;" />'


output_area = widgets.Output()
depth_slider = widgets.IntSlider(
    value=3,
    min=1,
    max=10,
    step=1,
    description='최대 깊이 (Max Depth):',
    continuous_update=False,
    style={'description_width': 'initial'},
    layout=widgets.Layout(width='80%')
)


def update_tree(change):
    depth = change['new']
    with output_area:
        output_area.clear_output(wait=True)
        chart_html = draw_decision_boundary(depth)

        overfitting_warning = ""
        if depth >= 7:
            overfitting_warning = """
            <div style="background-color:#fffbeb; border-left:4px solid #f59e0b; padding:10px; color:#b45309; font-size:0.85em; margin-top:10px;">
                ⚠️ <strong>과적합(Overfitting) 발생:</strong> 트리가 데이터의 사소한 노이즈까지 학습하여 결정 경계가 지나치게 잘게 쪼개지고 있습니다. 새로운 데이터에 대한 일반화 성능이 떨어질 위험이 높습니다.
            </div>
            """
        elif depth <= 2:
            overfitting_warning = """
            <div style="background-color:#eff6ff; border-left:4px solid #3b82f6; padding:10px; color:#1d4ed8; font-size:0.85em; margin-top:10px;">
                ℹ️ <strong>과소적합(Underfitting) 의심:</strong> 깊이가 너무 얕아 데이터의 전반적인 비선형 구조를 충분히 분류하지 못하고 있습니다.
            </div>
            """

        html_str = f"""
        <div style="font-family: sans-serif; display: flex; flex-direction: column; align-items: center; gap: 10px; max-width: 550px; margin: 10px 0; padding: 15px; border: 1px solid #e2e8f0; border-radius: 12px; background-color: #ffffff;">
            {chart_html}
            {overfitting_warning}
        </div>
        """
        display(HTML(html_str))


depth_slider.observe(update_tree, names='value')

display(HTML("<h4 style='color: #1e3a8a;'>🌳 의사결정 나무 시뮬레이터 (슬라이더를 조절하며 과적합을 체험해 보세요)</h4>"))
display(depth_slider)
display(output_area)
update_tree({'new': depth_slider.value})
```

---

## Section 6: 전통적 기계 학습 (3) - 서포트 벡터 머신 (Support Vector Machine, SVM)

> **💡 핵심 요약:** 결정 경계(Hyperplane)와 이에 인접한 데이터 포인트(Support Vector) 간의 간격(Margin)을 최대화하여 최고의 분류 일반화 경계를 구축하는 강력한 지도학습 모델.

* **6.1 모델 개념 및 커널 트릭:**
  * **마진 극대화 (Margin Maximization):** 두 클래스 간의 최단 거리를 가진 관측치를 기점으로 서포트 벡터를 식별하고 그 마진을 최대화하는 선을 설계.
  * **커널 트릭 (Kernel Trick):** 저차원에서 분리하기 어려운 비선형 데이터를 고차원(High Dimension) 특징 공간으로 투사(Mapping)하여 초평면 분류를 가능하게 만드는 연산 (예: RBF 커널).
* **6.2 이전 한계 극복:**
  * 선형/로지스틱 회귀가 비선형 비평면 데이터를 전혀 분류하지 못하던 한계를, 커널 함수 연산을 통해 고밀도 비선형 패턴도 정밀하게 사상하여 분류 성공.
* **6.3 모델의 한계점:**
  * 대용량 데이터셋에서 가중치 매트릭스 계산 속도가 매우 느리며, 노이즈가 강해 마진 침해가 클 때 규제 인자(C) 및 커널 하이퍼파라미터 조율 난이도가 매우 높음.

```python
# [Code Example] SVM 초매개변수(C, Gamma) 조절에 따른 마진 및 결정 경계 실시간 시뮬레이터
import ipywidgets as widgets
from IPython.display import display, HTML
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.svm import SVC
import io
import base64

X_svm, y_svm = make_moons(n_samples=100, noise=0.2, random_state=42)


def draw_svm_boundary(C, gamma):
    clf = SVC(kernel='rbf', C=C, gamma=gamma, random_state=42)
    clf.fit(X_svm, y_svm)

    x_min, x_max = X_svm[:, 0].min() - 0.5, X_svm[:, 0].max() + 0.5
    y_min, y_max = X_svm[:, 1].min() - 0.5, X_svm[:, 1].max() + 0.5
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.02),
                         np.arange(y_min, y_max, 0.02))

    Z = clf.decision_function(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    plt.figure(figsize=(6, 4))
    plt.contourf(xx, yy, Z, levels=[-100, 0, 100],
                 alpha=0.3, cmap=plt.cm.coolwarm)
    plt.contour(xx, yy, Z, colors='k',
                levels=[-1, 0, 1], alpha=0.8, linestyles=['--', '-', '--'])

    plt.scatter(X_svm[y_svm == 0][:, 0], X_svm[y_svm == 0][:, 1],
                color='#ef4444', edgecolors='k', label='Class 0', s=40)
    plt.scatter(X_svm[y_svm == 1][:, 0], X_svm[y_svm == 1][:, 1],
                color='#3b82f6', edgecolors='k', label='Class 1', s=40)

    sv = clf.support_vectors_
    plt.scatter(sv[:, 0], sv[:, 1], s=100, facecolors='none',
                edgecolors='#10b981', linewidths=1.5, label='Support Vectors')

    plt.title(
        f"SVM Decision Boundary (C: {C}, Gamma: {gamma})",
        fontsize=11,
        fontweight='bold',
        pad=10)
    plt.xlabel("Feature 1", fontsize=9)
    plt.ylabel("Feature 2", fontsize=9)
    plt.legend(loc="upper left", fontsize=8)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150)
    plt.close()
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    return f'<img src="data:image/png;base64,{img_str}" style="border-radius: 8px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); width: 100%; max-width: 480px;" />'


output_area = widgets.Output()
c_slider = widgets.FloatLogSlider(
    value=1.0,
    base=10,
    min=-2,
    max=3,
    step=1,
    description='C (규제강도):',
    layout=widgets.Layout(
        width='45%'))
gamma_slider = widgets.FloatLogSlider(
    value=1.0,
    base=10,
    min=-2,
    max=2,
    step=0.5,
    description='Gamma (커널범위):',
    layout=widgets.Layout(
        width='45%'))


def update_svm(change):
    C = c_slider.value
    gamma = gamma_slider.value
    with output_area:
        output_area.clear_output(wait=True)
        chart_html = draw_svm_boundary(C, gamma)

        info_msg = ""
        if C >= 100:
            info_msg = """
            <div style="background-color:#fef2f2; border-left:4px solid #ef4444; padding:10px; color:#991b1b; font-size:0.85em; margin-top:10px;">
                ⚠️ <strong>C 값 매우 큼:</strong> 오차를 거의 허용하지 않는 하드 마진(Hard Margin)에 가까워져 복잡한 결정 경계를 생성하지만, 과적합 위험이 있습니다.
            </div>
            """
        elif C <= 0.1:
            info_msg = """
            <div style="background-color:#eff6ff; border-left:4px solid #3b82f6; padding:10px; color:#1d4ed8; font-size:0.85em; margin-top:10px;">
                ℹ️ <strong>C 값 매우 작음:</strong> 오차를 너그럽게 허용하는 소프트 마진(Soft Margin)으로, 결정 경계가 단순해지고 더 많은 마진 위반 데이터가 허용됩니다.
            </div>
            """

        html_str = f"""
        <div style="font-family: sans-serif; display: flex; flex-direction: column; align-items: center; gap: 10px; max-width: 550px; margin: 10px 0; padding: 15px; border: 1px solid #e2e8f0; border-radius: 12px; background-color: #ffffff;">
            {chart_html}
            {info_msg}
        </div>
        """
        display(HTML(html_str))


c_slider.observe(update_svm, names='value')
gamma_slider.observe(update_svm, names='value')

display(HTML("<h4 style='color: #1e3a8a;'>⚡ SVM 초매개변수 대시보드 (C와 Gamma 조절에 따른 서포트 벡터 변화 관찰)</h4>"))
display(widgets.HBox([c_slider, gamma_slider]))
display(output_area)
update_svm(None)
```

---

## Section 7: 전통적 기계 학습 (4) - K-평균 군집화 (K-Means Clustering)

> **💡 핵심 요약:** 레이블(정답)이 없는 데이터셋을 사전에 정의한 군집 수($K$)에 맞추어 유사성(유클리드 거리)만을 기준으로 자율 군집화하는 대표적 비지도 학습 알고리즘.

* **7.1 모델 개념 및 작동 단계:**
  * **거리 기반 자율 군집화:** 임의의 중심점(Centroid)을 지정한 후, 각 데이터 포인트를 가장 가까운 중심점에 할당하고(할당), 할당된 데이터들의 평균 위치로 중심점을 이동(업데이트)하는 과정을 수렴할 때까지 반복.
* **7.2 이전 한계 극복:**
  * 지도학습의 고질적 한계인 레이블링 구축 비용을 전면 극복하고, 데이터 고유의 기하학적 분포 특성만을 기반으로 유사 그룹군을 자율 분류 가능.
* **7.3 모델의 한계점:**
  * 초기 설정한 K 값과 초기 중심점 배치 위치에 수렴 성능이 극도로 좌절되기 쉬우며, 원형/타원형이 아닌 복잡하고 구불구불한 비선형 기하학적 모양의 클러스터 분리에는 한계가 존재함.

```python
# [Code Example] K-평균(K-Means) 군집화 중심점 이동 및 수렴 실시간 시뮬레이터
import ipywidgets as widgets
from IPython.display import display, HTML
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.metrics import pairwise_distances_argmin
import io
import base64

# 클러스터용 데이터셋 고정 생성
X_cluster, _ = make_blobs(n_samples=150, centers=3,
                          cluster_std=0.8, random_state=101)

# 상태 저장용 글로벌 변수
centroids = None
labels = None
k_val = 3
step_count = 0


def init_kmeans(k):
    global centroids, labels, k_val, step_count
    k_val = k
    step_count = 0
    np.random.seed(42)
    idx = np.random.choice(len(X_cluster), k_val, replace=False)
    centroids = X_cluster[idx]
    labels = np.zeros(len(X_cluster), dtype=int)


def step_kmeans():
    global centroids, labels, step_count
    new_labels = pairwise_distances_argmin(X_cluster, centroids)
    new_centroids = np.array([X_cluster[new_labels == i].mean(axis=0) if np.sum(
        new_labels == i) > 0 else centroids[i] for i in range(k_val)])
    is_converged = np.allclose(
        centroids, new_centroids) and np.array_equal(
        labels, new_labels)
    centroids = new_centroids
    labels = new_labels
    step_count += 1
    return is_converged


def draw_kmeans():
    plt.figure(figsize=(6, 4))
    colors = ['#ef4444', '#3b82f6', '#10b981', '#f59e0b', '#8b5cf6']

    for i in range(k_val):
        points = X_cluster[labels == i]
        if len(points) > 0:
            plt.scatter(points[:, 0], points[:, 1], color=colors[i % len(
                colors)], edgecolors='k', alpha=0.6, s=30, label=f"Cluster {i+1}")
        plt.scatter(centroids[i, 0], centroids[i, 1], color=colors[i % len(
            colors)], marker='X', s=200, edgecolors='k', linewidths=2, zorder=10)

    plt.title(
        f"K-Means Clustering (K: {k_val}, Step: {step_count})",
        fontsize=11,
        fontweight='bold',
        pad=10)
    plt.xlabel("Feature 1", fontsize=9)
    plt.ylabel("Feature 2", fontsize=9)
    plt.legend(loc="upper right", fontsize=8)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150)
    plt.close()
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    return f'<img src="data:image/png;base64,{img_str}" style="border-radius: 8px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); width: 100%; max-width: 480px;" />'


output_area = widgets.Output()
k_slider = widgets.IntSlider(
    value=3,
    min=2,
    max=5,
    step=1,
    description='K (군집 수):',
    layout=widgets.Layout(
        width='50%'))
next_btn = widgets.Button(
    description="다음 수렴 단계 진행",
    button_style='info',
    icon='forward',
    layout=widgets.Layout(
        width='180px'))
reset_btn = widgets.Button(
    description="중심점 리셋",
    button_style='warning',
    icon='refresh',
    layout=widgets.Layout(
        width='120px'))


def on_k_change(change):
    init_kmeans(change['new'])
    update_display(False)


k_slider.observe(on_k_change, names='value')


def on_next_click(b):
    converged = step_kmeans()
    update_display(converged)


next_btn.on_click(on_next_click)


def on_reset_click(b):
    init_kmeans(k_slider.value)
    update_display(False)


reset_btn.on_click(on_reset_click)


def update_display(converged):
    with output_area:
        output_area.clear_output(wait=True)
        chart_html = draw_kmeans()

        status_msg = ""
        if converged:
            status_msg = """
            <div style="background-color:#dbeafe; border-left:4px solid #1e40af; padding:10px; color:#1e40af; font-size:0.85em; margin-top:10px; font-weight:bold;">
                🎉 K-Means 수렴 완료! 더 이상 중심점과 배정이 변하지 않습니다.
            </div>
            """
        else:
            status_msg = f"""
            <div style="color:#64748b; font-size:0.85em; margin-top:10px; font-style:italic;">
                중심점과 할당이 움직이고 있습니다. [다음 수렴 단계 진행]을 계속 눌러보세요.
            </div>
            """

        html_str = f"""
        <div style="font-family: sans-serif; display: flex; flex-direction: column; align-items: center; gap: 5px; max-width: 550px; margin: 10px 0; padding: 15px; border: 1px solid #e2e8f0; border-radius: 12px; background-color: #ffffff;">
            {chart_html}
            {status_msg}
        </div>
        """
        display(HTML(html_str))


init_kmeans(k_slider.value)

display(HTML("<h4 style='color: #1e3a8a;'>🧩 K-평균 군집화 자율 학습 (K 값을 정하고 단계별 수렴을 진행하세요)</h4>"))
display(widgets.HBox([k_slider, next_btn, reset_btn],
        layout=widgets.Layout(align_items='center', gap='10px')))
display(output_area)
update_display(False)
```


---

## Section 8: 인공 신경망 (Artificial Neural Network)

> **💡 핵심 요약:** 생물학적 뉴런의 동작 메커니즘을 모방한 기초적 계산 노드 설계. 데이터의 가중합 및 임계 활성화를 통해 다차원 신호를 조절하는 아키텍처 수립.

* **등장 배경 및 개념:** 생물학적 뇌의 뉴런 연결 구조를 단순화하여 수학적으로 모방하고, 입력 자극 정보에 대해 가중합과 활성화 임계값을 적용해 처리하는 기초 구조 제시.
* **이전 한계 극복 방법:** 정적 혹은 단순 연역 논리식 위주의 데이터를 동적 유전적 가중 결합 형태로 처리 가능한 신경 세포망 형태의 연산 가능성 증명.
* **해당 모델의 한계점:** 초기의 기계식 뉴런 구조는 가중치를 스스로 수정·학습할 수 있는 가중치 최적화 학습 알고리즘이 결여되어 있었음.

```python
# [Code Example] 인공 뉴런의 단일 계산 노드 및 활성화 함수 임계 매핑 시뮬레이터
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, HTML


def draw_neuron_chart(x1, x2, w1, w2, bias, activation_name):
    # 가중합 계산
    net_input = x1 * w1 + x2 * w2 + bias

    # 활성화 함수 값 계산
    if activation_name == 'Sigmoid':
        act_val = 1 / (1 + np.exp(-net_input))
        def act_func(z): return 1 / (1 + np.exp(-z))
    elif activation_name == 'ReLU':
        act_val = max(0.0, net_input)
        def act_func(z): return np.maximum(0, z)
    else:  # Tanh
        act_val = np.tanh(net_input)
        def act_func(z): return np.tanh(z)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    fig.patch.set_facecolor('#0f172a')

    # 1. 뉴런 네트워크 다이어그램 (좌측)
    ax_net = axes[0]
    ax_net.set_facecolor('#1e293b')
    ax_net.axis('off')

    # 노드 좌표 정의
    nodes = {
        'x1': (0.1, 0.7),
        'x2': (0.1, 0.3),
        'neuron': (0.5, 0.5),
        'out': (0.9, 0.5)
    }

    # 노드 그리기
    # 입력 노드
    ax_net.scatter([nodes['x1'][0],
                    nodes['x2'][0]],
                   [nodes['x1'][1],
                    nodes['x2'][1]],
                   color='#38bdf8',
                   s=800,
                   edgecolor='white',
                   linewidth=2,
                   zorder=5)
    ax_net.text(
        nodes['x1'][0],
        nodes['x1'][1],
        f"x1\n{
            x1:.1f}",
        ha='center',
        va='center',
        color='white',
        fontweight='bold',
        fontsize=10)
    ax_net.text(
        nodes['x2'][0],
        nodes['x2'][1],
        f"x2\n{
            x2:.1f}",
        ha='center',
        va='center',
        color='white',
        fontweight='bold',
        fontsize=10)

    # 가중치 결합선 그리기
    # w1 결합선 (두께는 가중치 절대값에 비례, 양수 파랑, 음수 빨강)
    color_w1 = '#60a5fa' if w1 >= 0 else '#f87171'
    width_w1 = max(1.0, abs(w1) * 3)
    ax_net.annotate(
        '',
        xy=nodes['neuron'],
        xytext=nodes['x1'],
        arrowprops=dict(
            arrowstyle="->",
            color=color_w1,
            lw=width_w1,
            shrinkA=15,
            shrinkB=25))
    ax_net.text(
        0.28,
        0.63,
        f"w1: {
            w1:.1f}",
        color=color_w1,
        fontweight='bold',
        fontsize=9,
        bbox=dict(
            facecolor='#0f172a',
            alpha=0.6,
            edgecolor='none'))

    # w2 결합선
    color_w2 = '#60a5fa' if w2 >= 0 else '#f87171'
    width_w2 = max(1.0, abs(w2) * 3)
    ax_net.annotate(
        '',
        xy=nodes['neuron'],
        xytext=nodes['x2'],
        arrowprops=dict(
            arrowstyle="->",
            color=color_w2,
            lw=width_w2,
            shrinkA=15,
            shrinkB=25))
    ax_net.text(
        0.28,
        0.37,
        f"w2: {
            w2:.1f}",
        color=color_w2,
        fontweight='bold',
        fontsize=9,
        bbox=dict(
            facecolor='#0f172a',
            alpha=0.6,
            edgecolor='none'))

    # 뉴런 연산 노드
    neuron_color = '#a855f7' if act_val > 0 else '#64748b'
    ax_net.scatter(
        nodes['neuron'][0],
        nodes['neuron'][1],
        color=neuron_color,
        s=1500,
        edgecolor='white',
        linewidth=2.5,
        zorder=5)
    ax_net.text(
        nodes['neuron'][0],
        nodes['neuron'][1],
        f"Neuron\nz:{
            net_input:.2f}\nb:{
            bias:.1f}",
        ha='center',
        va='center',
        color='white',
        fontweight='bold',
        fontsize=9)

    # 출력선 그리기
    ax_net.annotate(
        '',
        xy=nodes['out'],
        xytext=nodes['neuron'],
        arrowprops=dict(
            arrowstyle="->",
            color='#c084fc',
            lw=3,
            shrinkA=35,
            shrinkB=15))

    # 출력 노드
    ax_net.scatter(
        nodes['out'][0],
        nodes['out'][1],
        color='#10b981',
        s=800,
        edgecolor='white',
        linewidth=2,
        zorder=5)
    ax_net.text(
        nodes['out'][0],
        nodes['out'][1],
        f"Out\na:{
            act_val:.2f}",
        ha='center',
        va='center',
        color='white',
        fontweight='bold',
        fontsize=9)

    ax_net.set_title(
        "Neuron Connection & Computation Graph",
        color='white',
        fontsize=12,
        fontweight='bold',
        pad=10)

    # 2. 활성화 함수 그래프 (우측)
    ax_act = axes[1]
    ax_act.set_facecolor('#1e293b')

    # 함수 스냅샷
    z_range = np.linspace(-6, 6, 200)
    ax_act.plot(z_range, act_func(z_range), color='#38bdf8',
                lw=2.5, label=f"{activation_name} Function")
    ax_act.axvline(0, color='white', alpha=0.3, ls='--')
    ax_act.axhline(0, color='white', alpha=0.3, ls='--')

    # 현재 포인트 표시
    ax_act.scatter(
        net_input,
        act_val,
        color='#f43f5e',
        s=120,
        edgecolor='white',
        linewidth=1.5,
        zorder=10,
        label=f'Current Input (z={
            net_input:.2f})')
    ax_act.set_title(
        f"Activation Curve: {activation_name}",
        color='white',
        fontsize=12,
        fontweight='bold',
        pad=10)
    ax_act.set_xlabel("Net Input (z)", color='white')
    ax_act.set_ylabel("Activation Output (a)", color='white')
    ax_act.set_xlim(-6, 6)
    ax_act.set_ylim(-1.2 if activation_name == 'Tanh' else -
                    0.2, 1.2 if activation_name == 'ReLU' else 1.2)
    ax_act.tick_params(colors='white')
    ax_act.grid(True, color='#ffffff', alpha=0.08)
    ax_act.legend(
        loc='upper left',
        facecolor='#0f172a',
        edgecolor='none',
        labelcolor='white')

    plt.tight_layout()
    plt.show()


# 슬라이더 컴포넌트 선언
x1_sld = widgets.FloatSlider(
    value=0.5,
    min=-1.0,
    max=1.0,
    step=0.1,
    description='Input x1:',
    style={
        'description_width': 'initial'},
    layout=widgets.Layout(
        width='30%'))
x2_sld = widgets.FloatSlider(
    value=0.8,
    min=-1.0,
    max=1.0,
    step=0.1,
    description='Input x2:',
    style={
        'description_width': 'initial'},
    layout=widgets.Layout(
        width='30%'))
w1_sld = widgets.FloatSlider(
    value=0.4,
    min=-2.0,
    max=2.0,
    step=0.2,
    description='Weight w1:',
    style={
        'description_width': 'initial'},
    layout=widgets.Layout(
        width='30%'))
w2_sld = widgets.FloatSlider(
    value=-0.2,
    min=-2.0,
    max=2.0,
    step=0.2,
    description='Weight w2:',
    style={
        'description_width': 'initial'},
    layout=widgets.Layout(
        width='30%'))
bias_sld = widgets.FloatSlider(
    value=-0.1,
    min=-2.0,
    max=2.0,
    step=0.1,
    description='Bias b:',
    style={
        'description_width': 'initial'},
    layout=widgets.Layout(
        width='30%'))
act_sel = widgets.Dropdown(
    options=[
        'Sigmoid',
        'ReLU',
        'Tanh'],
    value='Sigmoid',
    description='Activation:',
    style={
        'description_width': 'initial'},
    layout=widgets.Layout(
        width='30%'))

ui_ann = widgets.VBox([
    widgets.HBox([x1_sld, x2_sld, act_sel], layout=widgets.Layout(
        justify_content='space-between')),
    widgets.HBox([w1_sld, w2_sld, bias_sld], layout=widgets.Layout(
        justify_content='space-between'))
], layout=widgets.Layout(border='1px solid #475569', border_radius='8px', padding='10px', background='#1e293b'))

out_ann = widgets.interactive_output(draw_neuron_chart, {
    'x1': x1_sld, 'x2': x2_sld, 'w1': w1_sld, 'w2': w2_sld, 'bias': bias_sld, 'activation_name': act_sel
})

display(ui_ann, out_ann)
```

---

## Section 9: 단층 퍼셉트론 (Perceptron, 1957년)

> **💡 핵심 요약:** 프랑크 로젠블랫에 의해 제안된 가중치 자동 업데이트 학습 규칙 도입. 단일 결정 경계를 사용하는 이진 분류 기법으로, 선형 분리 불가능성(XOR 문제) 한계가 있었음.

* **등장 배경 및 개념:** 입력과 출력층으로만 구성된 구조에서 가중치를 오류에 따라 보정하는 학습 알고리즘(Perceptron Learning Rule)을 통합한 구체적 모델 출시.
* **이전 한계 극복 방법:** 오차가 발생했을 때 가중치를 규칙에 따라 스스로 반복 조정하여 선형 분류 경계선을 선형 학습시키는 자율 가중치 갱신 기틀 확립.
* **해당 모델의 한계점:** 선형 분리 가능한 문제만 풀 수 있어, 입력 데이터 분포가 비선형인 XOR 등 간단한 기초 논리 조합조차 판별하지 못하는 치명적인 한계 노출.

```python
# [Code Example] 단층 퍼셉트론 선형 분류기 시뮬레이터 (논리 게이트 학습 및 XOR 선형 불가능 시각화)
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, HTML

# 4개 논리 게이트 입력 정보 사전 정의
gate_data = {
    'AND': {'X': np.array([[0, 0], [0, 1], [1, 0], [1, 1]]), 'y': np.array([0, 0, 0, 1])},
    'OR': {'X': np.array([[0, 0], [0, 1], [1, 0], [1, 1]]), 'y': np.array([0, 1, 1, 1])},
    'NAND': {'X': np.array([[0, 0], [0, 1], [1, 0], [1, 1]]), 'y': np.array([1, 1, 1, 0])},
    'XOR': {'X': np.array([[0, 0], [0, 1], [1, 0], [1, 1]]), 'y': np.array([0, 1, 1, 0])}
}

# 퍼셉트론 상태 가중치 초기화
W = np.random.uniform(-1, 1, 2)
b = np.random.uniform(-0.5, 0.5)
current_gate = 'AND'
epoch_count = 0


def step_perceptron_training(X, y, lr=0.1):
    global W, b, epoch_count
    error_occurred = False

    # 4개 샘플에 대해 순차 업데이트
    for idx in range(len(X)):
        x = X[idx]
        target = y[idx]

        # 순방향 계산 (계단 활성화)
        net = np.dot(x, W) + b
        pred = 1 if net >= 0 else 0

        # 오차 업데이트 규칙
        error = target - pred
        if error != 0:
            W = W + lr * error * x
            b = b + lr * error
            error_occurred = True

    epoch_count += 1
    return not error_occurred


def draw_perceptron_boundary(gate_name):
    X = gate_data[gate_name]['X']
    y = gate_data[gate_name]['y']

    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')

    # 데이터 포인트 플로팅
    colors = ['#ef4444' if label == 0 else '#3b82f6' for label in y]
    ax.scatter(X[:, 0], X[:, 1], c=colors, s=250,
               edgecolor='white', linewidth=2.5, zorder=5)

    # 라벨 표기
    for i, x in enumerate(X):
        ax.text(
            x[0],
            x[1] + 0.08,
            f"Val: {
                y[i]}",
            color='white',
            ha='center',
            fontweight='bold',
            fontsize=9)

    # 결정 경계선 그리기 (w1*x1 + w2*x2 + b = 0 => x2 = -(w1*x1 + b) / w2)
    x_range = np.linspace(-0.5, 1.5, 100)

    if abs(W[1]) > 1e-5:
        y_boundary = -(W[0] * x_range + b) / W[1]
        ax.plot(x_range, y_boundary, color='#f59e0b', lw=3,
                label=f'Decision Boundary: {W[0]:.2f}x1 + {W[1]:.2f}x2 + {b:.2f} = 0')
    else:
        # w2가 0인 수직선 처리
        x_val = -b / W[0] if abs(W[0]) > 1e-5 else 0
        ax.axvline(x_val, color='#f59e0b', lw=3, label='Vertical Boundary')

    ax.set_xlim(-0.4, 1.4)
    ax.set_ylim(-0.4, 1.4)
    ax.set_title(
        f"Perceptron boundary for '{gate_name}' (Epoch: {epoch_count})",
        color='white',
        fontsize=13,
        fontweight='bold',
        pad=10)
    ax.tick_params(colors='white')
    ax.grid(True, color='#ffffff', alpha=0.08)
    ax.legend(
        loc='upper right',
        facecolor='#0f172a',
        edgecolor='none',
        labelcolor='white')

    plt.tight_layout()
    plt.show()


out_perc = widgets.Output()


def update_perc_dashboard():
    with out_perc:
        out_perc.clear_output(wait=True)
        draw_perceptron_boundary(current_gate)


def on_gate_change(change):
    global W, b, current_gate, epoch_count
    current_gate = change['new']
    epoch_count = 0
    # 새로운 난수로 가중치 리셋
    W = np.random.uniform(-1, 1, 2)
    b = np.random.uniform(-0.5, 0.5)
    update_perc_dashboard()


def on_perc_step_click(b_btn):
    X = gate_data[current_gate]['X']
    y = gate_data[current_gate]['y']
    converged = step_perceptron_training(X, y)

    with info_area_perc:
        info_area_perc.clear_output(wait=True)
        if converged:
            msg = f"<div style='background-color:#dbeafe; border-left:4px solid #1e40af; padding:8px; color:#1e40af; font-size:12px; font-weight:bold;'>🎉 '{current_gate}' 수렴 완료! 완벽하게 분리되었습니다.</div>"
        else:
            msg = f"<div style='color:#94a3b8; font-size:11px; font-style:italic;'>경계가 데이터 오차에 반응하여 이동하는 과정입니다. 계속 학습 버튼을 누르세요.</div>"
            if current_gate == 'XOR' and epoch_count >= 15:
                msg += "<div style='background-color:#fee2e2; border-left:4px solid #ef4444; padding:8px; color:#991b1b; font-size:12px; margin-top:5px; font-weight:bold;'>⚠️ XOR은 선형 분리 불가능(Linear Non-separable)하여 무한히 회전 수렴에 실패합니다.</div>"
        display(HTML(msg))

    update_perc_dashboard()


def on_perc_reset_click(b_btn):
    global W, b, epoch_count
    epoch_count = 0
    W = np.random.uniform(-1, 1, 2)
    b = np.random.uniform(-0.5, 0.5)
    info_area_perc.clear_output()
    update_perc_dashboard()


# 위젯 선언
sel_gate = widgets.Dropdown(
    options=[
        'AND',
        'OR',
        'NAND',
        'XOR'],
    value='AND',
    description='Gate:',
    layout=widgets.Layout(
        width='30%'))
btn_perc_step = widgets.Button(
    description="Train 1 Epoch",
    button_style='success',
    icon='play',
    layout=widgets.Layout(
        width='32%'))
btn_perc_reset = widgets.Button(
    description="Reset Line",
    button_style='danger',
    icon='refresh',
    layout=widgets.Layout(
        width='32%'))

btn_perc_step.on_click(on_perc_step_click)
btn_perc_reset.on_click(on_perc_reset_click)
sel_gate.observe(on_gate_change, names='value')

info_area_perc = widgets.Output()

ui_perc = widgets.VBox([
    widgets.HBox([sel_gate, btn_perc_step, btn_perc_reset],
                 layout=widgets.Layout(justify_content='space-between')),
    info_area_perc
], layout=widgets.Layout(border='1px solid #475569', border_radius='8px', padding='10px', background='#1e293b'))

display(ui_perc, out_perc)
update_perc_dashboard()
```

---

## Section 10: 다층 퍼셉트론 (MLP - Multi-Layer Perceptron, 1980년대)

> **💡 핵심 요약:** 단층 퍼셉트론의 선형 분리 불가능(XOR 문제) 한계를 다층 구조와 오차 역전파(Backpropagation) 알고리즘으로 해결함.

* **등장 배경 및 개념:** 단층 퍼셉트론이 XOR 논리 게이트를 해결하지 못하는 한계 극복을 위해, 은닉층(Hidden Layer)을 추가하고 비선형 활성화 함수를 도입하여 다차원 공간을 매핑함.
* **이전 한계 극복 방법:** 오차 역전파(Backpropagation) 알고리즘을 통해 출력 오차를 역방향으로 전파하여 은닉층 가중치를 자율적으로 학습함.
* **해당 모델의 한계점:** 층이 깊어질수록 기울기가 사라지는 기울기 소실(Vanishing Gradient) 현상이 발생하고, 1차원 벡터 입력 방식으로 인해 공간적·시간적 순차 데이터를 효율적으로 처리하지 못함.

```python
# [Code Example] 다층 퍼셉트론(MLP)의 XOR 비선형 분리 경계면 수렴 시뮬레이터
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, HTML

# XOR 데이터 정의
X_mlp = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0],
                     [1.0, 1.0]], dtype=torch.float32)
y_mlp = torch.tensor([[0.0], [1.0], [1.0], [0.0]], dtype=torch.float32)


class VisMLP(nn.Module):
    def __init__(self):
        super(VisMLP, self).__init__()
        # 은닉 레이어 추가
        self.fc1 = nn.Linear(2, 6)
        self.tanh = nn.Tanh()  # 결합을 위해 tanh 사용
        self.fc2 = nn.Linear(6, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        return self.sigmoid(self.fc2(self.tanh(self.fc1(x))))


model_mlp = VisMLP()
optimizer_mlp = optim.Adam(model_mlp.parameters(), lr=0.08)
criterion_mlp = nn.BCELoss()
epoch_mlp_total = 0


def train_mlp_epochs(epochs=50):
    global epoch_mlp_total
    model_mlp.train()
    for _ in range(epochs):
        optimizer_mlp.zero_grad()
        preds = model_mlp(X_mlp)
        loss = criterion_mlp(preds, y_mlp)
        loss.backward()
        optimizer_mlp.step()
    epoch_mlp_total += epochs


def draw_mlp_decision_boundary():
    model_mlp.eval()
    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')

    # 그리드 평면에 대해 모델 예측 렌더링
    xx, yy = np.meshgrid(np.linspace(-0.5, 1.5, 100),
                         np.linspace(-0.5, 1.5, 100))
    grid_inputs = torch.tensor(
        np.c_[
            xx.ravel(),
            yy.ravel()],
        dtype=torch.float32)

    with torch.no_grad():
        preds = model_mlp(grid_inputs).numpy().reshape(xx.shape)

    # 확률 경계면 채우기
    contour = ax.contourf(xx, yy, preds, levels=20, cmap='Spectral', alpha=0.7)
    cbar = fig.colorbar(contour, ax=ax)
    cbar.ax.yaxis.set_tick_params(color='white')
    cbar.ax.set_ylabel('Model Probability output', color='white', labelpad=5)
    plt.setp(plt.getp(cbar.ax.axes, 'yticklabels'), color='white')

    # 4개 데이터 원본 오버레이
    X_np = X_mlp.numpy()
    y_np = y_mlp.numpy().flatten()
    colors = ['#ff2a2a' if l == 0 else '#2a82ff' for l in y_np]

    ax.scatter(X_np[:, 0], X_np[:, 1], c=colors, s=200,
               edgecolor='white', linewidth=2.5, zorder=10)
    for i, x in enumerate(X_np):
        ax.text(x[0],
                x[1] + 0.08,
                f"Label: {int(y_np[i])}",
                color='white',
                ha='center',
                fontweight='bold',
                fontsize=9)

    ax.set_xlim(-0.4, 1.4)
    ax.set_ylim(-0.4, 1.4)
    ax.set_title(
        f"MLP XOR Decision Space (Total Epochs: {epoch_mlp_total})",
        color='white',
        fontsize=13,
        fontweight='bold',
        pad=10)
    ax.tick_params(colors='white')
    ax.grid(True, color='#ffffff', alpha=0.05)

    plt.tight_layout()
    plt.show()


out_mlp = widgets.Output()


def update_mlp_view():
    with out_mlp:
        out_mlp.clear_output(wait=True)
        draw_mlp_decision_boundary()


def on_mlp_train_click(b_btn):
    train_mlp_epochs(100)
    update_mlp_view()


def on_mlp_reset_click(b_btn):
    global model_mlp, optimizer_mlp, epoch_mlp_total
    model_mlp = VisMLP()
    optimizer_mlp = optim.Adam(model_mlp.parameters(), lr=0.08)
    epoch_mlp_total = 0
    update_mlp_view()


# 위젯 조립
btn_mlp_train = widgets.Button(
    description="Train 100 Epochs",
    button_style='success',
    icon='play',
    layout=widgets.Layout(
        width='45%'))
btn_mlp_reset = widgets.Button(
    description="Reset Weights",
    button_style='danger',
    icon='refresh',
    layout=widgets.Layout(
        width='45%'))

btn_mlp_train.on_click(on_mlp_train_click)
btn_mlp_reset.on_click(on_mlp_reset_click)

ui_mlp = widgets.HBox([btn_mlp_train, btn_mlp_reset],
                      layout=widgets.Layout(justify_content='space-around'))

display(ui_mlp, out_mlp)
update_mlp_view()
```

---

## Section 11: 합성곱 신경망 (CNN - Convolutional Neural Networks, 1990년대~2010년대)

> **💡 핵심 요약:** 이미지의 공간 정보 유실 문제를 합성곱(Convolution)과 풀링(Pooling) 연산을 통한 로컬 특징 추출로 해결하여 시각 분야 혁신을 주도함.

* **등장 배경 및 개념:** MLP는 이미지를 1차원으로 직렬화하여 처리하므로 픽셀 간 공간 인접 정보가 유실됨. 이를 보완하기 위해 가중치 공유(Weight sharing)와 국소 수용야(Local receptive field) 개념을 적용한 합성곱 필터 도입.
* **이전 한계 극복 방법:** 이미지 위치 이동이나 변형에 강인한 특징 공간 표현이 가능해졌으며, 가중치 공유 덕분에 학습해야 할 매개변수의 수를 획기적으로 줄여 계산 효율을 극대화함.
* **해당 모델의 한계점:** 텍스트나 음성처럼 단어의 선후 관계 및 긴 문맥적 맥락(Sequential dependency)이 중요한 순차적 시계열 데이터 모델링에는 적합하지 않음.

```python
# [Code Example] CNN의 합성곱(Convolution) 공간 필터 특징 검출 피처맵 시뮬레이터
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 가상 8x8 입력 이미지 (굵은 가로 및 세로선으로 패턴 설정)
base_img = np.array([
    [0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0],
    [1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0],
    [1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0],
    [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    [0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0]
])

# 3x3 필터 종류 사전 정의
filter_types = {
    'Average Blur (평활화)': np.ones((3, 3)) / 9.0,
    'Sobel Horizontal (가로 에지)': np.array([
        [-1, -2, -1],
        [0,  0,  0],
        [1,  2,  1]
    ]),
    'Sobel Vertical (세로 에지)': np.array([
        [-1,  0,  1],
        [-2,  0,  2],
        [-1,  0,  1]
    ]),
    'Laplacian (에지 엠보싱)': np.array([
        [0, -1,  0],
        [-1,  4, -1],
        [0, -1,  0]
    ])
}


def apply_convolution_2d(img, kernel):
    h, w = img.shape
    kh, kw = kernel.shape
    out_h = h - kh + 1
    out_w = w - kw + 1
    feature_map = np.zeros((out_h, out_w))

    for i in range(out_h):
        for j in range(out_w):
            roi = img[i:i+kh, j:j+kw]
            feature_map[i, j] = np.sum(roi * kernel)

    return feature_map


def draw_cnn_filter_view(filter_name):
    kernel = filter_types[filter_name]
    feature_map = apply_convolution_2d(base_img, kernel)

    fig, axes = plt.subplots(
        1, 3, figsize=(
            12, 4), gridspec_kw={
            'width_ratios': [
                1.2, 0.8, 1.2]})
    fig.patch.set_facecolor('#0f172a')

    # 1. 원본 이미지
    im0 = axes[0].imshow(base_img, cmap='gray', vmin=0, vmax=1)
    axes[0].set_title(
        "Input Image (8x8)",
        color='white',
        fontweight='bold',
        fontsize=11)
    axes[0].tick_params(colors='white')
    # 셀 값 텍스트 오버레이
    for i in range(8):
        for j in range(8):
            axes[0].text(j,
                         i,
                         f"{base_img[i,
                                     j]:.0f}",
                         color='blue' if base_img[i,
                                                  j] > 0.5 else 'white',
                         ha='center',
                         va='center',
                         fontsize=8,
                         fontweight='bold')

    # 2. 3x3 필터 커널
    axes[1].imshow(kernel, cmap='coolwarm', vmin=-2, vmax=2)
    axes[1].set_title(
        f"Filter: {
            filter_name.split()[0]}",
        color='white',
        fontweight='bold',
        fontsize=10)
    axes[1].axis('off')
    for i in range(3):
        for j in range(3):
            axes[1].text(j,
                         i,
                         f"{kernel[i,
                                   j]:.2f}",
                         color='black',
                         ha='center',
                         va='center',
                         fontsize=10,
                         fontweight='bold')

    # 3. 출력 피처맵
    min_f, max_f = feature_map.min(), feature_map.max()
    norm_val = max(abs(min_f), abs(max_f), 1e-5)
    im2 = axes[2].imshow(
        feature_map,
        cmap='magma',
        vmin=-norm_val,
        vmax=norm_val)
    axes[2].set_title(
        "Feature Map (6x6)",
        color='white',
        fontweight='bold',
        fontsize=11)
    axes[2].tick_params(colors='white')
    for i in range(6):
        for j in range(6):
            axes[2].text(j, i, f"{feature_map[i, j]:.1f}", color='yellow' if abs(
                feature_map[i, j]) > 0.5 else 'white', ha='center', va='center', fontsize=8, fontweight='bold')

    plt.tight_layout()
    plt.show()


sel_filter = widgets.Dropdown(options=list(filter_types.keys()), value='Sobel Vertical (세로 에지)',
                              description='Select Filter:', style={'description_width': 'initial'}, layout=widgets.Layout(width='60%'))

ui_cnn = widgets.HBox(
    [sel_filter],
    layout=widgets.Layout(
        justify_content='center',
        padding='10px'))
out_cnn = widgets.interactive_output(
    draw_cnn_filter_view, {
        'filter_name': sel_filter})

title_cnn = widgets.HTML("""
<div style="background: linear-gradient(135deg, #455a64, #607d8b); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: sans-serif;">Convolution Feature Mapping Dashboard</h3>
    <p style="color: #eceff1; margin: 5px 0 0 0; font-size: 13px;">선택한 필터 커널에 따라 가로/세로 경계선이 어떻게 피처맵으로 고해상도 검출되는지 관찰하세요.</p>
</div>
""")

display(title_cnn, ui_cnn, out_cnn)
```

---

## Section 12: 순환 신경망 및 LSTM (RNN & LSTM, 1990년대~2010년대)

> **💡 핵심 요약:** 시계열 및 텍스트 등 가변 길이 순차 데이터를 순환 연결 구조로 해결하되, 장기 의존성(Long-term dependency) 소실 한계를 게이트 구조(Cell State)의 LSTM으로 극복함.

* **등장 배경 및 개념:** 입력 차원이 고정된 기존 모델들과 달리, 이전 시점의 은닉 상태(Hidden State)를 현재 시점의 입력과 함께 재귀적으로 순환시켜 시간적 순서 정보를 인코딩함.
* **이전 한계 극복 방법:** 일반 RNN은 시퀀스가 길어질수록 기울기 소실/폭발로 앞선 정보를 잊는 '장기 의존성 문제'가 있었으나, LSTM은 셀 상태(Cell State)와 입력·망각·출력 게이트를 도입하여 장기 기억을 안정적으로 유지함.
* **해당 모델의 한계점:** 토큰을 순차적으로 하나씩 처리해야 하는 순차적 계산 연산 한계로 인해 GPU 병렬 연산의 성능을 극대화하지 못하며, 시퀀스가 매우 길어질 경우 여전히 정보 유실이 발생함.

```python
# [Code Example] RNN과 LSTM의 타임스텝 은닉 상태 장기 의존성(Memory Decay/Keep) 시뮬레이션
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 가상 타임스텝 토큰들
tokens = [
    "Input_0 (I)",
    "Input_1 (love)",
    "Input_2 (deep)",
    "Input_3 (learning)"]
num_steps = len(tokens)

# 정보 잔존 강도 시뮬레이션 계산
# Vanilla RNN은 decay가 심하고, LSTM은 cell state 보호 덕에 길게 보존됨


def calculate_memory_intensity(cell_type, forget_rate):
    rnn_history = []
    lstm_history = []

    # 0단계에서 들어온 정보 "I"의 은닉 상태 내 가중치 지수
    current_rnn = 1.0
    current_lstm = 1.0

    for t in range(num_steps):
        rnn_history.append(current_rnn)
        lstm_history.append(current_lstm)

        # RNN: 순방향 가중합 반복에 따른 정보 지수 희석 (t승 비례 소실)
        current_rnn *= (1.0 - forget_rate * 1.5)
        current_rnn = max(0.0, current_rnn)

        # LSTM: Cell State 보호를 통해 억제
        current_lstm *= (1.0 - forget_rate * 0.25)

    return rnn_history if cell_type == 'Vanilla RNN' else lstm_history


def draw_sequential_memory_view(cell_type, forget_rate):
    history = calculate_memory_intensity(cell_type, forget_rate)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')

    # 바 차트 그리기
    colors = ['#f87171' if cell_type ==
              'Vanilla RNN' else '#60a5fa' for _ in range(num_steps)]
    bars = ax.bar(
        tokens,
        history,
        color=colors,
        edgecolor='white',
        alpha=0.85,
        width=0.5)

    # 수치 텍스트 표시
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2.0,
                h + 0.02,
                f"{h*100:.1f}%",
                ha='center',
                va='bottom',
                color='white',
                fontweight='bold')

    ax.set_ylim(0, 1.15)
    ax.set_ylabel(
        "Retained Signal Intensity of 'Input_0 (I)'",
        color='white',
        fontsize=10)
    ax.set_title(
        f"Memory Retention Profile of Initial Token: {cell_type}",
        color='white',
        fontsize=13,
        fontweight='bold',
        pad=10)
    ax.tick_params(colors='white')
    ax.grid(True, color='#ffffff', alpha=0.08)

    # 한계 지점 점선 표시
    ax.axhline(0.2, color='#ef4444', ls='--', alpha=0.8,
               label='Critical Information Loss Barrier (20%)')
    ax.legend(facecolor='#0f172a', edgecolor='none', labelcolor='white')

    plt.tight_layout()
    plt.show()


rad_cell = widgets.RadioButtons(options=['Vanilla RNN', 'LSTM (with Cell State Gate)'], value='Vanilla RNN',
                                description='Cell Type:', style={'description_width': 'initial'})
sld_forget = widgets.FloatSlider(value=0.3, min=0.1, max=0.5, step=0.05, description='Forgetting Rate:',
                                 style={'description_width': 'initial'}, layout=widgets.Layout(width='50%'))

ui_seq = widgets.HBox([rad_cell, sld_forget], layout=widgets.Layout(
    justify_content='space-around', align_items='center', padding='10px'))
out_seq = widgets.interactive_output(
    draw_sequential_memory_view, {
        'cell_type': rad_cell, 'forget_rate': sld_forget})

title_seq = widgets.HTML("""
<div style="background: linear-gradient(135deg, #b71c1c, #d32f2f); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: sans-serif;">RNN vs LSTM Long-Term Memory Simulation</h3>
    <p style="color: #ffcdd2; margin: 5px 0 0 0; font-size: 13px;">타임스텝이 전개될 때 Vanilla RNN의 급격한 정보 소실 한계와, LSTM의 영구 보존 능력을 수치적으로 체감하세요.</p>
</div>
""")

display(title_seq, ui_seq, out_seq)
```

---

## Section 14: Seq2Seq와 어텐션 메커니즘 (Seq2Seq & Attention, 2014~2015년)

> **💡 핵심 요약:** 인코더-디코더의 고정 크기 컨텍스트 벡터 병목 현상을 입력 시퀀스의 모든 시점 상태를 가중 평가하는 어텐션(Attention) 메커니즘으로 해결함.

* **등장 배경 및 개념:** 번역, 요약 등 입력과 출력의 시퀀스 길이가 다른 문제를 해결하기 위해 정보를 압축하는 인코더(Encoder)와 생성하는 디코더(Decoder) 구조 도입.
* **이전 한계 극복 방법:** 인코더가 전체 입력을 하나의 고정 크기 벡터로 압축 시 앞부분 정보가 소실되는 병목을 해결함. 디코더가 매 단어 예측 시 입력의 어느 단어에 주목(Attention)할지 유사도 점수(Alignment score)를 동적으로 계산하여 적용함.
* **해당 모델의 한계점:** 기반 엔진이 여전히 순방향/역방향 순환 신경망(RNN 계열)에 종속되어 있어 시퀀스 단위 병렬 학습 불가 및 장거리 문맥 관계 포착 속도 저하 문제가 지속됨.

```python
# [Code Example] Seq2Seq 번역기 내적 가중치 연동 동적 Attention Map 시뮬레이터
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 가상 번역 문장 매칭 데이터셋
sentences = {
    'French to English': {
        'src': ["Je", "suis", "etudiant"],
        'tgt': ["I", "am", "a", "student"],
        'matrix': np.array([
            [0.9, 0.05, 0.05],  # I -> Je(0.9)
            [0.1, 0.8,  0.1],   # am -> suis(0.8)
            [0.1, 0.2,  0.7],   # a -> etudiant(0.7)
            [0.05, 0.05, 0.9]   # student -> etudiant(0.9)
        ])
    },
    'Korean to English': {
        'src': ["나는", "학생", "입니다"],
        'tgt': ["I", "am", "a", "student"],
        'matrix': np.array([
            [0.85, 0.1,  0.05],  # I -> 나는(0.85)
            [0.1,  0.1,  0.8],  # am -> 입니다(0.8)
            [0.15, 0.7,  0.15],  # a -> 학생(0.7)
            [0.05, 0.9,  0.05]  # student -> 학생(0.9)
        ])
    }
}


def draw_attention_mapping(pair_name, decoder_step):
    data = sentences[pair_name]
    src = data['src']
    tgt = data['tgt']
    matrix = data['matrix']

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    fig.patch.set_facecolor('#0f172a')

    # 1. 어텐션 연결 다이어그램 (좌측)
    ax_diag = axes[0]
    ax_diag.set_facecolor('#1e293b')
    ax_diag.axis('off')

    # 노드 배치
    src_x, tgt_x = 0.2, 0.8
    src_y = np.linspace(0.8, 0.2, len(src))
    tgt_y = np.linspace(0.85, 0.15, len(tgt))

    # 소스(인코더) 노드 그리기
    for i, s_word in enumerate(src):
        ax_diag.scatter(src_x, src_y[i], color='#3b82f6', s=500, zorder=5)
        ax_diag.text(
            src_x - 0.04,
            src_y[i],
            s_word,
            color='white',
            ha='right',
            va='center',
            fontweight='bold',
            fontsize=10)

    # 타겟(디코더) 노드 그리기 (현재 스텝은 노란색 강조)
    for j, t_word in enumerate(tgt):
        is_current = (j == decoder_step)
        node_color = '#eab308' if is_current else '#a855f7'
        ax_diag.scatter(tgt_x, tgt_y[j], color=node_color, s=500, zorder=5)
        ax_diag.text(
            tgt_x + 0.04,
            tgt_y[j],
            t_word,
            color='white',
            ha='left',
            va='center',
            fontweight='bold',
            fontsize=10)

    # 가중치 굵기 결합 연결선 그리기
    current_weights = matrix[decoder_step]
    for i in range(len(src)):
        alpha = current_weights[i]
        line_w = max(0.5, alpha * 6)
        line_color = '#eab308' if alpha > 0.4 else '#64748b'
        line_alpha = max(0.1, alpha)
        ax_diag.plot([src_x, tgt_x], [src_y[i], tgt_y[j]],
                     color=line_color, lw=line_w, alpha=line_alpha, zorder=1)

    ax_diag.set_title(
        f"Alignment connections for target: '{
            tgt[decoder_step]}'",
        color='white',
        fontsize=11,
        fontweight='bold',
        pad=10)

    # 2. 2D 어텐션 가이트 맵 (우측)
    ax_map = axes[1]
    ax_map.set_facecolor('#1e293b')

    im = ax_map.imshow(matrix, cmap='magma', vmin=0, vmax=1)

    ax_map.set_xticks(np.arange(len(src)))
    ax_map.set_yticks(np.arange(len(tgt)))
    ax_map.set_xticklabels(src, color='white', fontweight='bold')
    ax_map.set_yticklabels(tgt, color='white', fontweight='bold')

    # 현재 디코더 스텝 표시 상자
    rect = plt.Rectangle(
        (-0.5,
         decoder_step - 0.5),
        len(src),
        1,
        fill=False,
        edgecolor='#10b981',
        linewidth=3,
        zorder=10)
    ax_map.add_patch(rect)

    ax_map.set_title(
        "2D Attention Weight Matrix Map",
        color='white',
        fontsize=12,
        fontweight='bold',
        pad=10)
    ax_map.tick_params(colors='white')

    plt.tight_layout()
    plt.show()


# 컨트롤러 배치
sel_pair = widgets.Dropdown(
    options=list(
        sentences.keys()),
    value='Korean to English',
    description='Language Pair:',
    style={
        'description_width': 'initial'})
sld_step = widgets.IntSlider(
    value=0,
    min=0,
    max=3,
    step=1,
    description='Decoder Step:',
    style={
        'description_width': 'initial'})

ui_attn = widgets.HBox([sel_pair, sld_step], layout=widgets.Layout(
    justify_content='space-around', padding='10px'))
out_attn = widgets.interactive_output(
    draw_attention_mapping, {
        'pair_name': sel_pair, 'decoder_step': sld_step})

title_attn = widgets.HTML("""
<div style="background: linear-gradient(135deg, #4a148c, #7b1fa2); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: sans-serif;">Translation Alignment Attention Mapping</h3>
    <p style="color: #e1bee7; margin: 5px 0 0 0; font-size: 13px;">디코더 단어를 한 단계씩 넘기며 소스 인코더 문장의 어떤 성분을 가장 강하게 응시하는지 연결선을 관찰하세요.</p>
</div>
""")

display(title_attn, ui_attn, out_attn)
```

---

## Section 15: 트랜스포머 (Transformer, 2017년)

> **💡 핵심 요약:** 순환 신경망(RNN)을 전면 배제하고 자가 어텐션(Self-Attention)과 멀티헤드 어텐션 구조만을 사용하여 시퀀스 내 병렬 연산 및 장거리 문맥 학습을 완성함.

* **등장 배경 및 개념:** 기존 RNN 기반 어텐션의 연산 속도 한계를 극복하기 위해 제안됨. 입력 데이터의 순서 정보를 인코딩하는 위치 인코딩(Positional Encoding)을 도입하여 순방향 순환 과정 없이 단어 간의 전역적 관계를 계산함.
* **이전 한계 극복 방법:** 전체 시퀀스를 한 번에 처리할 수 있어 GPU 병렬 처리 효율이 비약적으로 증가함. 어텐션 경로 길이가 상수로 축소되어 시퀀스 길이에 무관하게 멀리 떨어진 단어 간의 장거리 종속성(Long-range dependency)을 왜곡 없이 유지함.
* **해당 모델의 한계점:** 시퀀스 길이가 늘어남에 따라 자가 어텐션 연산량이 시퀀스 길이의 제곱($O(N^2)$)으로 증가하여 매우 긴 문서 처리 시 메모리 요구량이 급증함.

```python
# [Code Example] 트랜스포머 멀티헤드 자가 어텐션(Multi-Head Self-Attention) 구조 대시보드
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 가상 텍스트 문장 단어 리스트
tokens = [
    "The",
    "animal",
    "didn't",
    "cross",
    "street",
    "because",
    "it",
    "was",
    "tired"]
n_tok = len(tokens)

# 2개 가상 헤드의 어텐션 가중치 매트릭스 정의
# Head 1: it -> animal 관계 (지시대명사 명사 매치 포커스)
head_1 = np.zeros((n_tok, n_tok))
for i in range(n_tok):
    head_1[i, i] = 0.6  # 자기 자신에 대한 어텐션
head_1[6, 1] = 0.8  # 'it' -> 'animal' 집중
head_1[6, 6] = 0.1
# 가중치 정규화
for i in range(n_tok):
    head_1[i] = head_1[i] / np.sum(head_1[i])

# Head 2: cross -> street 관계 (동사 목적어 매치 포커스)
head_2 = np.zeros((n_tok, n_tok))
for i in range(n_tok):
    head_2[i, i] = 0.5
head_2[3, 4] = 0.85  # 'cross' -> 'street' 집중
head_2[8, 1] = 0.7  # 'tired' -> 'animal' 집중
for i in range(n_tok):
    head_2[i] = head_2[i] / np.sum(head_2[i])


def draw_transformer_self_attention(head_select):
    matrix = head_1 if head_select == 'Head 1 (지시대명사-명사 연계)' else head_2
    color_map = 'Blues' if head_select == 'Head 1 (지시대명사-명사 연계)' else 'Greens'

    fig, axes = plt.subplots(
        1, 2, figsize=(
            12, 5), gridspec_kw={
            'width_ratios': [
                1.3, 1.0]})
    fig.patch.set_facecolor('#0f172a')

    # 1. 자가 어텐션 연결선 다이어그램 (좌측)
    ax_diag = axes[0]
    ax_diag.set_facecolor('#1e293b')
    ax_diag.axis('off')

    # 단어들을 수직 양쪽에 정렬해 선으로 연결
    ys = np.linspace(0.85, 0.15, n_tok)
    left_x, right_x = 0.2, 0.8

    for i, tok in enumerate(tokens):
        ax_diag.scatter([left_x, right_x], [ys[i], ys[i]],
                        color='#8b5cf6', s=100, zorder=5)
        ax_diag.text(
            left_x - 0.03,
            ys[i],
            tok,
            color='white',
            ha='right',
            va='center',
            fontweight='bold',
            fontsize=9)
        ax_diag.text(
            right_x + 0.03,
            ys[i],
            tok,
            color='white',
            ha='left',
            va='center',
            fontweight='bold',
            fontsize=9)

    # 연결선 긋기
    for i in range(n_tok):
        for j in range(n_tok):
            weight = matrix[i, j]
            if weight > 0.05:
                line_w = weight * 6
                alpha = max(0.08, weight)
                line_color = '#3b82f6' if head_select.startswith(
                    'Head 1') else '#10b981'
                ax_diag.plot([left_x, right_x], [ys[i], ys[j]],
                             color=line_color, lw=line_w, alpha=alpha, zorder=1)

    ax_diag.set_title(
        "Self-Attention Connection Diagram",
        color='white',
        fontsize=12,
        fontweight='bold',
        pad=10)

    # 2. 2D 어텐션 맵 (우측)
    ax_map = axes[1]
    ax_map.set_facecolor('#1e293b')

    im = ax_map.imshow(matrix, cmap=color_map, vmin=0, vmax=1)

    ax_map.set_xticks(np.arange(n_tok))
    ax_map.set_yticks(np.arange(n_tok))
    ax_map.set_xticklabels(
        tokens,
        color='white',
        fontweight='bold',
        rotation=45,
        ha='right')
    ax_map.set_yticklabels(tokens, color='white', fontweight='bold')

    # 어텐션 셀 값 오버레이
    for i in range(n_tok):
        for j in range(n_tok):
            val = matrix[i, j]
            if val > 0.1:
                ax_map.text(j,
                            i,
                            f"{val:.1f}",
                            color='black' if val > 0.5 else 'white',
                            ha='center',
                            va='center',
                            fontsize=8,
                            fontweight='bold')

    ax_map.set_title(
        "Head Attention Map",
        color='white',
        fontsize=12,
        fontweight='bold',
        pad=10)
    ax_map.tick_params(colors='white')

    plt.tight_layout()
    plt.show()


rad_head = widgets.RadioButtons(options=['Head 1 (지시대명사-명사 연계)', 'Head 2 (동사-목적어 구조 연계)'],
                                value='Head 1 (지시대명사-명사 연계)', description='Select Head:', style={'description_width': 'initial'})

ui_trans = widgets.HBox(
    [rad_head],
    layout=widgets.Layout(
        justify_content='center',
        padding='10px'))
out_trans = widgets.interactive_output(
    draw_transformer_self_attention, {
        'head_select': rad_head})

title_trans = widgets.HTML("""
<div style="background: linear-gradient(135deg, #311b92, #512da8); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: sans-serif;">Transformer Multi-Head Self-Attention</h3>
    <p style="color: #d1c4e9; margin: 5px 0 0 0; font-size: 13px;">멀티헤드들이 각기 다른 언어학적 맥락(대명사 연결 vs 주동목 구조)에 병렬 집중하는 실제 원리를 체험하세요.</p>
</div>
""")

display(title_trans, ui_trans, out_trans)
```

---

## Section 16: 대규모 언어 모델의 태동 (BERT & GPT, 2018~2019년)

> **💡 핵심 요약:** 트랜스포머 블록을 기반으로 무라벨 대용량 데이터 사전 학습(Pre-training) 후 다운스트림 태스크에 미세 조정(Fine-tuning)하는 이중 단계 학습 패러다임 도입.

* **등장 배경 및 개념:** 대규모 말뭉치를 활용한 자가 학습 방식을 차용함. 문맥 양방향을 예측하는 인코더 계열의 BERT와 문장 내 이전 단어로 다음 단어를 단방향 생성하는 디코더 계열의 GPT로 대별됨.
* **이전 한계 극복 방법:** 태스크마다 모델 구조를 처음부터 새로 개발해야 하던 기존 기계 학습 방식에서 탈피하여, 사전에 학습된 강력한 언어 표상 능력을 기반으로 소량의 전용 레이어와 데이터 미세 조정만으로 다양한 언어 태스크에서 최고 수준의 성능 도달 가능.
* **해당 모델의 한계점:** 모델 매개변수 크기가 기하급수적으로 확대됨에 따라 상용 기업 중심의 컴퓨팅 인프라 독점 및 막대한 학습 탄소 배출 문제 발생. 또한 정밀 튜닝이 없는 한 복잡한 복합 상식 추론 영역에서의 오류(Hallucination)가 상존함.

```python
# [Code Example] 트랜스포머 기반 대규모 언어 모델(GPT & BERT) 토큰화 및 마스킹 시뮬레이터
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, HTML

# 간단한 띄어쓰기 및 특수문자 분리 기반 가상 토크나이저 (Subword 토크나이저 모사)


def mock_tokenize(text):
    import re
    # 구두점 분리 및 소문자화
    text = re.sub(r'([.,!?])', r' \1', text.lower())
    words = text.split()
    tokens = []
    # 가상의 Subword 분할 (긴 단어를 임의로 분할)
    for w in words:
        if len(w) > 6:
            tokens.extend([w[:4], "##" + w[4:]])
        else:
            tokens.append(w)
    return tokens


def draw_masking_matrices(text, mask_idx):
    tokens = mock_tokenize(text)
    if not tokens:
        tokens = ["[EMPTY]"]
    n_tok = len(tokens)

    # 제한된 토큰 길이로 시각화 (최대 12개)
    if n_tok > 12:
        tokens = tokens[:12]
        n_tok = 12

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    fig.patch.set_facecolor('#0f172a')

    # 1. GPT 방식: 인과관계 마스킹 (Causal Mask)
    ax_gpt = axes[0]
    ax_gpt.set_facecolor('#1e293b')

    causal_mask = np.tril(np.ones((n_tok, n_tok)))
    im_gpt = ax_gpt.imshow(causal_mask, cmap='Blues', vmin=0, vmax=1)

    ax_gpt.set_xticks(np.arange(n_tok))
    ax_gpt.set_yticks(np.arange(n_tok))
    ax_gpt.set_xticklabels(
        tokens,
        color='white',
        rotation=45,
        ha='right',
        fontweight='bold',
        fontsize=9)
    ax_gpt.set_yticklabels(
        tokens,
        color='white',
        fontweight='bold',
        fontsize=9)

    for i in range(n_tok):
        for j in range(n_tok):
            val = causal_mask[i, j]
            text_color = 'white' if val == 1 else '#64748b'
            ax_gpt.text(
                j,
                i,
                '1' if val == 1 else '0\n(Mask)',
                ha='center',
                va='center',
                color=text_color,
                fontsize=8)

    ax_gpt.set_title(
        "GPT Causal Masking (Look-ahead block)",
        color='white',
        fontsize=12,
        pad=10,
        fontweight='bold')

    # 2. BERT 방식: 마스크 언어 모델 (MLM Masking)
    ax_bert = axes[1]
    ax_bert.set_facecolor('#1e293b')

    # 2D Attention 공간 (기본은 All-to-All)
    bert_mask = np.ones((n_tok, n_tok))

    # 타겟 인덱스 마스킹 토큰으로 치환
    bert_tokens = tokens.copy()
    mask_target = mask_idx % n_tok if n_tok > 0 else 0
    bert_tokens[mask_target] = "[MASK]"

    # MASK 토큰 행/열 강조를 위해 시각적 가중치 조정
    bert_mask[mask_target, :] = 0.5
    bert_mask[:, mask_target] = 0.5
    bert_mask[mask_target, mask_target] = 0.8

    im_bert = ax_bert.imshow(bert_mask, cmap='Greens', vmin=0, vmax=1)

    ax_bert.set_xticks(np.arange(n_tok))
    ax_bert.set_yticks(np.arange(n_tok))
    ax_bert.set_xticklabels(
        bert_tokens,
        color='white',
        rotation=45,
        ha='right',
        fontweight='bold',
        fontsize=9)
    ax_bert.set_yticklabels(
        bert_tokens,
        color='white',
        fontweight='bold',
        fontsize=9)

    # MASK 셀 하이라이트 박스
    rect = plt.Rectangle((-0.5, mask_target-0.5), n_tok, 1,
                         fill=False, edgecolor='#ef4444', lw=2)
    ax_bert.add_patch(rect)

    ax_bert.set_title(
        "BERT Masked Language Model (Bidirectional)",
        color='white',
        fontsize=12,
        pad=10,
        fontweight='bold')

    plt.tight_layout()
    plt.show()


# UI 컨트롤러
txt_sentence = widgets.Text(value="Artificial intelligence is transforming the world.",
                            placeholder="Enter a sentence...", description="Input text:",
                            layout=widgets.Layout(width='60%'))
sld_mask_idx = widgets.IntSlider(value=2, min=0, max=10, step=1, description='BERT Mask Index:',
                                 style={'description_width': 'initial'}, layout=widgets.Layout(width='30%'))

ui_llm = widgets.HBox([txt_sentence, sld_mask_idx], layout=widgets.Layout(
    justify_content='center', padding='10px'))
out_llm = widgets.interactive_output(
    draw_masking_matrices, {
        'text': txt_sentence, 'mask_idx': sld_mask_idx})

title_llm = widgets.HTML("""
<div style="background: linear-gradient(135deg, #004d40, #00897b); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: sans-serif;">LLM Tokenization & Masking Mechanism (GPT vs BERT)</h3>
    <p style="color: #b2dfdb; margin: 5px 0 0 0; font-size: 13px;">입력 문장이 Subword 단위로 토큰화(토큰 확인)되는 과정을 보고, 단방향 생성 GPT 마스크와 양방향 문맥 BERT 마스크의 차이를 확인하세요.</p>
</div>
""")

display(title_llm, ui_llm, out_llm)
```

---

## Section 17: 변이형 오토인코더 (VAE - Variational Autoencoder, 2013년~)

> **💡 핵심 요약:** 인코더를 통해 데이터를 가우시안 확률 분포(Latent Space)로 사상하고, 디코더를 통해 이를 다시 재구성하며 평균(Mean)과 분산(Variance)을 학습하는 방식. 재구성 오차(Reconstruction Loss)와 KL 발산(KL Divergence) 손실 함수를 결합한 최초의 현대 확률론적 생성 모델.

* **등장 배경 및 개념:** 기존의 오토인코더는 데이터의 저차원 특징을 단순 압축 및 해제하는 매핑을 수행하였기에, 잠재 공간에 중간 빈 곳(Gap)이 존재하여 임의의 값을 샘플링해 새로운 데이터를 복원 생성하는 것이 불가능했다. VAE는 잠재 공간에 표준 정규 분포 $N(0, I)$를 따르도록 제약조건(KL Divergence Loss)을 인코더에 부여함으로써, 잠재 공간 전체를 연속적이고 조밀한 연속체 분포로 형성한다.
* **이전 한계 극복 방법:** 데이터의 결정론적 복원에 그치지 않고, 잠재 공간의 임의 지점 $z$를 선택하여 완전히 새로운 스타일의 데이터를 연속적으로 모사해 생성할 수 있다. 인코더의 출력을 단일 벡터가 아닌 평균($\mu$)과 분산($\sigma$)으로 정의하고, 미분 불가능한 무작위 샘플링 연산을 극복하기 위해 $z = \mu + \sigma \odot \epsilon$ (단, $\epsilon \sim N(0, I)$)의 형태로 바꾸는 '재매개변수화 트릭(Reparameterization Trick)'을 도입하여 엔드투엔드 역전파(Backpropagation) 학습을 구현하였다.
* **해당 모델의 한계점:** 모든 데이터 픽셀의 오차를 최소화하는 단순 재구성 손실(주로 MSE 또는 Cross Entropy)에 기댄 탓에 고주파수(High-frequency)의 선명한 경계 정보를 평균화해버려 생성된 결과물이 다소 흐릿하거나 뭉개진(Blurry) 품질을 띠게 된다.

```python
# [Code Example] VAE의 잠재 공간(Latent Space) 2D 샘플링 및 기하학 구조 복원 시뮬레이터
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 가상 VAE 디코더 함수 정의
# Latent Vector z1, z2를 입력받아 2D 기하 데이터(나비 또는 심장 형태의 곡선)를 찌그러뜨리거나 회전 변환


def virtual_decoder(z1, z2):
    t = np.linspace(0, 2 * np.pi, 200)
    # 기본 하트 곡선 공식
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)

    # 잠재 공간 변수 z1, z2를 통한 스케일 변환 및 전단/회전
    scale_x = 1.0 + z1 * 0.5
    scale_y = 1.0 + z2 * 0.5
    shear = z1 * z2 * 0.3

    # 비선형 매핑 효과
    x_gen = scale_x * x + shear * y
    y_gen = scale_y * y + np.sin(z1) * x

    return x_gen, y_gen

# 시각화 대시보드 업데이트 함수


def update_vae_plot(z1, z2):
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    # Left Panel: Latent Space Map
    axes[0].set_facecolor('#1a1a2e')
    grid_z1, grid_z2 = np.meshgrid(
        np.linspace(-3, 3, 50), np.linspace(-3, 3, 50))
    axes[0].contourf(
        grid_z1,
        grid_z2,
        np.sqrt(
            grid_z1**2 +
            grid_z2**2),
        cmap='magma',
        alpha=0.6)
    axes[0].scatter(
        z1,
        z2,
        color='#00f7ff',
        s=150,
        edgecolor='white',
        linewidth=2,
        zorder=5,
        label='Current z')
    axes[0].set_title("Latent Space (2D Gaussian Prior)",
                      color='white', fontsize=12, pad=10)
    axes[0].set_xlabel("Latent Variable z1", color='white')
    axes[0].set_ylabel("Latent Variable z2", color='white')
    axes[0].tick_params(colors='white')
    axes[0].grid(True, color='#ffffff', alpha=0.1)
    axes[0].legend(loc='upper right')

    # Right Panel: Decoded Reconstructed Space
    axes[1].set_facecolor('#16161a')
    x_gen, y_gen = virtual_decoder(z1, z2)
    axes[1].plot(
        x_gen,
        y_gen,
        color='#ff007f',
        linewidth=3,
        label='Decoded Shape')
    axes[1].scatter(
        x_gen,
        y_gen,
        c=np.linspace(
            0,
            1,
            200),
        cmap='spring',
        s=10,
        alpha=0.8)
    axes[1].set_title(
        f"Decoded Data Space (z=[{
            z1:.2f}, {
            z2:.2f}])",
        color='white',
        fontsize=12,
        pad=10)
    axes[1].set_xlim(-30, 30)
    axes[1].set_ylim(-30, 30)
    axes[1].tick_params(colors='white')
    axes[1].grid(True, color='#ffffff', alpha=0.1)
    axes[1].legend(loc='upper right')

    fig.patch.set_facecolor('#0f0f1b')
    plt.tight_layout()
    plt.show()


# 슬라이더 구성
z1_slider = widgets.FloatSlider(value=0.0, min=-2.5, max=2.5, step=0.1, description='Latent z1:',
                                style={'description_width': 'initial'},
                                layout=widgets.Layout(width='45%'))
z2_slider = widgets.FloatSlider(value=0.0, min=-2.5, max=2.5, step=0.1, description='Latent z2:',
                                style={'description_width': 'initial'},
                                layout=widgets.Layout(width='45%'))

# 아웃풋 바인딩
ui = widgets.HBox([z1_slider, z2_slider], layout=widgets.Layout(
    justify_content='center', padding='10px'))
out = widgets.interactive_output(
    update_vae_plot, {
        'z1': z1_slider, 'z2': z2_slider})

# UI 헤더 디자인
title_widget = widgets.HTML("""
<div style="background: linear-gradient(135deg, #7b1fa2, #e91e63); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">VAE Latent Space Interpolator Dashboard</h3>
    <p style="color: #fce4ec; margin: 5px 0 0 0; font-size: 13px;">조밀하게 연결된 가우시안 잠재 공간을 탐색하며 형태의 연속적 전이를 경험하세요.</p>
</div>
""")

display(title_widget, ui, out)
```

---

## Section 18: 생성적 적대 신경망 (GAN - Generative Adversarial Networks, 2014년~)

> **💡 핵심 요약:** 생성기(Generator)와 판별기(Discriminator)가 Minimax Game 목적 함수를 가지고 적대적으로 경쟁하며 진짜 같은 가짜 데이터를 모사하는 원리.

* **등장 배경 및 개념:** VAE 계열 모델의 흐릿한 이미지 한계를 해결하기 위해 등장했다. 판별기는 가짜 데이터와 진짜 데이터를 정교하게 식별해내려 하고, 생성기는 이러한 판별기를 완벽히 속여 0.5의 판별 확률을 얻는 것을 목표로 삼는 게임 이론적 접근법을 취한다.
* **이전 한계 극복 방법:** 화소 간의 평균 오차를 최소화하는 단순 재구성 손실에서 탈피하여, 판별기가 진짜처럼 판단하는 고차원의 고주파 디테일을 학습할 수 있어 매우 선명하고 현실감 넘치는 생성을 가능하게 만들었다.
* **해당 모델의 한계점:** 두 경쟁자가 균형점(Nash Equilibrium)에 도달하도록 유도하는 과정이 매우 예민하고 불안정하여, 생성기가 극히 제한된 유사한 형태만 찍어내는 모드 붕괴(Mode Collapse) 현상이 잦고, 판별기가 초기에 너무 빨리 학습하면 경사도가 소실되어(Gradient Vanishing) 더 이상 학습이 진척되지 않는 경우가 많다.

```python
# [Code Example] 1차원 가우시안 분포 매칭을 활용한 실시간 GAN(Generative Adversarial Net) 학습 시뮬레이터
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# 가상의 GAN 네트워크 정의


class SimpleGenerator(nn.Module):
    def __init__(self):
        super(SimpleGenerator, self).__init__()
        # 1D Noise z -> 1D Data x
        self.fc = nn.Sequential(
            nn.Linear(1, 16),
            nn.ReLU(),
            nn.Linear(16, 1)
        )

    def forward(self, z):
        return self.fc(z)


class SimpleDiscriminator(nn.Module):
    def __init__(self):
        super(SimpleDiscriminator, self).__init__()
        # 1D Data x -> Probability (0 ~ 1)
        self.fc = nn.Sequential(
            nn.Linear(1, 16),
            nn.ReLU(),
            nn.Linear(16, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.fc(x)


# 모델 초기화
G = SimpleGenerator()
D = SimpleDiscriminator()

# 최적화 도구 및 손실 함수
criterion = nn.BCELoss()
optimizer_G = optim.Adam(G.parameters(), lr=0.01)
optimizer_D = optim.Adam(D.parameters(), lr=0.01)

# 진짜 데이터 분포 파라미터 (평균: 4.0, 표준편차: 0.7)
real_mean = 4.0
real_std = 0.7

# 시각화 대시보드
out_gan = widgets.Output()


def train_gan_steps(steps=20):
    G.train()
    D.train()

    for _ in range(steps):
        # 1. 판별기(Discriminator) 학습
        optimizer_D.zero_grad()

        # 진짜 데이터 샘플링
        real_data = torch.randn(64, 1) * real_std + real_mean
        real_labels = torch.ones(64, 1)
        output_real = D(real_data)
        loss_D_real = criterion(output_real, real_labels)

        # 가짜 데이터 생성 및 샘플링
        noise = torch.randn(64, 1)
        fake_data = G(noise)
        fake_labels = torch.zeros(64, 1)
        output_fake = D(fake_data.detach())
        loss_D_fake = criterion(output_fake, fake_labels)

        loss_D = loss_D_real + loss_D_fake
        loss_D.backward()
        optimizer_D.step()

        # 2. 생성기(Generator) 학습
        optimizer_G.zero_grad()
        # 생성기가 판별기를 속이도록 (진짜 레이블 1을 유도)
        output_fake_for_G = D(fake_data)
        loss_G = criterion(output_fake_for_G, real_labels)
        loss_G.backward()
        optimizer_G.step()


def update_gan_dashboard(change=None):
    with out_gan:
        clear_output(wait=True)
        G.eval()
        D.eval()

        # 데이터 분포 드로잉을 위한 샘플링
        noise = torch.randn(1000, 1)
        with torch.no_grad():
            generated_samples = G(noise).numpy().flatten()

        real_samples = np.random.normal(real_mean, real_std, 1000)

        # Plot 설정
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.set_facecolor('#1a1a2e')
        fig.patch.set_facecolor('#0f0f1b')

        # 히스토그램 그리기
        ax.hist(
            real_samples,
            bins=40,
            density=True,
            color='#4caf50',
            alpha=0.6,
            label='Real Data N(4.0, 0.7)')
        ax.hist(
            generated_samples,
            bins=40,
            density=True,
            color='#e91e63',
            alpha=0.6,
            label='Generator (Fake Data)')

        # 판별기의 확률 경계 시각화
        x_grid = torch.linspace(0, 8, 200).view(-1, 1)
        with torch.no_grad():
            d_probs = D(x_grid).numpy().flatten()
        ax.plot(
            x_grid.numpy().flatten(),
            d_probs,
            color='#ffeb3b',
            linewidth=2.5,
            linestyle='--',
            label='Discriminator D(x)')

        ax.set_title(
            "1D GAN adversarial distribution matching",
            color='white',
            fontsize=14,
            pad=10)
        ax.set_xlabel("Data Value (x)", color='white')
        ax.set_ylabel("Probability Density / D Output", color='white')
        ax.set_xlim(0, 8)
        ax.set_ylim(0, 1.2)
        ax.tick_params(colors='white')
        ax.grid(True, color='#ffffff', alpha=0.1)
        ax.legend(
            loc='upper right',
            facecolor='#16161a',
            edgecolor='white',
            labelcolor='white')

        plt.show()

# 버튼 이벤트 핸들러


def on_btn_train_click(b):
    train_gan_steps(50)
    update_gan_dashboard()


def on_btn_reset_click(b):
    global G, D, optimizer_G, optimizer_D
    G = SimpleGenerator()
    D = SimpleDiscriminator()
    optimizer_G = optim.Adam(G.parameters(), lr=0.01)
    optimizer_D = optim.Adam(D.parameters(), lr=0.01)
    update_gan_dashboard()


# 위젯 UI 조립
btn_train = widgets.Button(
    description="Train 50 Steps",
    button_style='success',
    icon='play')
btn_reset = widgets.Button(
    description="Reset Weights",
    button_style='danger',
    icon='refresh')
btn_train.on_click(on_btn_train_click)
btn_reset.on_click(on_btn_reset_click)

controls = widgets.HBox([btn_train, btn_reset], layout=widgets.Layout(
    justify_content='center', gap='15px'))

title_gan = widgets.HTML("""
<div style="background: linear-gradient(135deg, #1b5e20, #4caf50); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">Adversarial GAN Training Simulator</h3>
    <p style="color: #e8f5e9; margin: 5px 0 0 0; font-size: 13px;">생성기가 판별기를 속이며 진짜 가우시안 분포 N(4.0, 0.7)로 점차 수렴해 나가는 과정을 확인해 보세요.</p>
</div>
""")

display(title_gan, controls, out_gan)
update_gan_dashboard()
```

---

## Section 19: 자기회귀 생성 모델과 흐름 기반 모델 (Autoregressive & Flow-based Models)

> **💡 핵심 요약:** 이전 토큰들에 의존해 다음 토큰을 순차적으로 생성하는 자기회귀 모델(PixelCNN, GPT 등)과, 가역 함수(Invertible function)와 자코비안 행렬식(Jacobian determinant)을 이용해 데이터 분포를 단순 가우시안으로 변환/복원하는 흐름 기반 생성 모델(Normalizing Flows, RealNVP).

* **등장 배경 및 개념:** GAN과 VAE가 확률 밀도 함수의 근사치(ELBO)나 적대적 손실 판정 함수에 우회적으로 의존하여 데이터의 구체적인 절대 확률(Exact Likelihood)을 측정할 수 없다는 이론적 한계를 해결하기 위해 탄생하였다.
* **이전 한계 극복 방법:** 데이터의 명시적 연속 확률 밀도를 자코비안 변환 공식을 통해 누적 계산하므로 오차 없는 정확한 Likelihood 계산과 최적화가 가능하다. 특히 가역 매핑(Invertible Mapping) 관계식 $z = f_k(x)$가 보장되어, 단순 정규 분포에서 복잡한 모양의 데이터를 만들어내는 전방향 생성(Generation)과 실제 데이터를 정규 분포로 투영하는 역방향 추론(Inference) 과정이 정보의 소실이나 왜곡 없이 1:1 완벽하게 연계된다.
* **해당 모델의 한계점:** 자기회귀 계열은 다음 단어/픽셀을 생성하기 위해 직전의 모든 요소 연산 결과가 선행적으로 마쳐져야 하므로 생성 병렬화가 원천적으로 불가능해 텍스트/이미지 대량 복사 시 극도의 속도 저하를 겪는다. 흐름 기반 모델은 가역 함수(자코비안 연산이 대각행렬식으로 매우 간단하게 분해되는 구조)여야 하는 극심한 수학적 구조 제약을 감당하기 위해 파라미터가 비대해져 모델 경량화가 어렵다.

```python
# [Code Example] 2D 정규화 흐름(Normalizing Flow) 가역 변환 시뮬레이션 대시보드
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 가역 매핑 함수 (Invertible Transformation Map)
# 2D Normalizing Flow의 결합 레이어(Coupling layer)와 전단(Shearing)을 가상으로 적층


def apply_flow(x, step, reverse=False):
    # x: shape (N, 2)
    y = x.copy()

    if not reverse:
        # 순방향: Base Distribution -> Target 복잡 분포
        if step >= 1:
            # Step 1: Non-linear Coupling (x2에 x1의 사인 변환 적용)
            y[:, 1] = y[:, 1] + 1.2 * np.sin(y[:, 0])
        if step >= 2:
            # Step 2: Shearing & Rotation
            theta = np.pi / 4
            rot_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                                   [np.sin(theta), np.cos(theta)]])
            y = y @ rot_matrix.T
        if step >= 3:
            # Step 3: Polynomial Warp (x1에 x2의 다항식 왜곡 적용)
            y[:, 0] = y[:, 0] + 0.3 * (y[:, 1] ** 2)
    else:
        # 역방향: 복잡 분포 -> Base 정규분포 복원
        if step >= 3:
            # Step 3 역변환
            y[:, 0] = y[:, 0] - 0.3 * (y[:, 1] ** 2)
        if step >= 2:
            # Step 2 역변환
            theta = -np.pi / 4
            rot_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                                   [np.sin(theta), np.cos(theta)]])
            y = y @ rot_matrix.T
        if step >= 1:
            # Step 1 역변환
            y[:, 1] = y[:, 1] - 1.2 * np.sin(y[:, 0])

    return y


# 난수 시드 고정 및 데이터 생성
np.random.seed(42)
base_data = np.random.randn(800, 2) * 0.7  # 표준 가우시안 2D 데이터


def update_flow_plot(step, direction):
    is_reverse = (direction == 'Inverse (To Gaussian z)')
    transformed = apply_flow(base_data, step, reverse=is_reverse)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_facecolor('#1e1e24')
    fig.patch.set_facecolor('#0f0f12')

    # 그라디언트 색상 매핑을 위해 반지름 계산
    r = np.sqrt(transformed[:, 0]**2 + transformed[:, 1]**2)
    scatter = ax.scatter(transformed[:,
                                     0],
                         transformed[:,
                                     1],
                         c=r,
                         cmap='cool',
                         s=20,
                         alpha=0.8,
                         edgecolor='black',
                         linewidth=0.3)

    # 텍스트 정보 표시
    mode_text = "Generation Mode (f(z))" if not is_reverse else "Inference Mode (f^-1(x))"
    ax.text(-4.5, 4.5, f"Mode: {mode_text}\nStep: {step}", color='white',
            bbox=dict(facecolor='#2a2a35', alpha=0.8, boxstyle='round,pad=0.5'))

    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.tick_params(colors='white')
    ax.grid(True, color='#ffffff', alpha=0.08)

    ax.set_title(
        f"2D Normalizing Flow Variable Transformation (Step {step})",
        color='white',
        fontsize=13,
        pad=10)
    fig.patch.set_facecolor('#0c0c0e')
    plt.show()


# 컨트롤러 배치
step_slider = widgets.IntSlider(value=0, min=0, max=3, step=1, description='Flow Step:',
                                style={'description_width': 'initial'}, layout=widgets.Layout(width='40%'))
direction_select = widgets.Dropdown(options=['Forward (To Complex x)', 'Inverse (To Gaussian z)'],
                                    value='Forward (To Complex x)', description='Flow Dir:',
                                    style={'description_width': 'initial'}, layout=widgets.Layout(width='45%'))

ui_flow = widgets.HBox([step_slider, direction_select], layout=widgets.Layout(
    justify_content='center', gap='15px'))
out_flow = widgets.interactive_output(
    update_flow_plot, {
        'step': step_slider, 'direction': direction_select})

title_flow = widgets.HTML("""
<div style="background: linear-gradient(135deg, #0d47a1, #1976d2); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">Normalizing Flow Transformation Dashboard</h3>
    <p style="color: #e3f2fd; margin: 5px 0 0 0; font-size: 13px;">가역(Invertible) 매핑 수식을 통해 데이터가 무손실로 꼬이고 다시 가우시안으로 펼쳐지는 과정을 추적해 보세요.</p>
</div>
""")

display(title_flow, ui_flow, out_flow)
```

---

## Section 20: 확산 모델 (Diffusion Models, 2020년~)

> **💡 핵심 요약:** 마르코프 체인 기반의 전방향 노이즈 추가(Forward process)와 U-Net 기반의 역방향 노이즈 제거(Reverse process) 과정을 학습하여 고품질 이미지를 복원하는 DDPM 및 DDIM.

* **등장 배경 및 개념:** 기존 GAN의 심각한 모드 붕괴 한계와 정규화 흐름(Flow) 모델이 가진 차원의 물리적 제약 요건을 타파하기 위해 개발되었다. 비평형 열역학의 확산 수식에 영감을 얻었으며, 데이터 분포에 여러 단계의 미세 가우시안 백색 잡음을 순차 주입하여 파괴하는 전방향(Forward) 프로세스와 그 파괴 과정을 되짚어 올라가는 역방향(Reverse) 노이즈 제거 신경망 프로세스를 핵심으로 사용한다.
* **이전 한계 극복 방법:** 노이즈 점진 분산($\beta_t$) 계획에 따라, 임의의 스텝 $t$에 해당하는 노이즈 이미지를 닫힌 꼴 공식(Closed-form formulation)으로 빠르게 사전 계산하여 다량 병렬 학습할 수 있다. 생성 단계에서는 백색 노이즈 데이터 상태에서 시작하여, 각 타임스텝의 누적 오차 잡음(Noise epsilon $\epsilon_t$)을 U-Net이 다단계로 미세 추정하여 하나씩 공제하는 방식으로 높은 생성 품질과 극한의 디테일 다양성을 확보한다.
* **해당 모델의 한계점:** 데이터 원형을 역추적해 복원하기 위해서 노이즈 공간에서부터 정방향 시퀀스 수십~수백 번의 디노이징 샘플링 루프(Sampling Step)를 회귀 실행해야 하므로, 병렬 디코딩 연산이 전혀 불가능하여 생성 레이턴시와 컴퓨팅 소비 효율성이 현저히 낮다.

```python
# [Code Example] 확산 모델(Diffusion Model) 전방향 노이즈화 및 역방향 디노이징 인터랙티브 위젯
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

# 하트 모양의 2D 점군 데이터 생성 (Original Data x_0)
np.random.seed(7)
t_vals = np.linspace(0, 2*np.pi, 500)
x0_x = 16 * np.sin(t_vals)**3
x0_y = 13 * np.cos(t_vals) - 5*np.cos(2*t_vals) - 2 * \
    np.cos(3*t_vals) - np.cos(4*t_vals)
x0 = np.vstack([x0_x, x0_y]).T * 0.15  # 적절한 비율 크기로 정규화

# Diffusion 스텝 매개변수
num_steps = 100
betas = np.linspace(1e-4, 0.04, num_steps)
alphas = 1.0 - betas
alphas_cumprod = np.cumprod(alphas)

# 임의의 스텝 t에 해당하는 데이터 x_t 생성 (Forward Process)


def get_forward_sample(x0, t, noise):
    if t == 0:
        return x0
    alpha_bar = alphas_cumprod[t-1]
    # x_t = sqrt(alpha_bar) * x0 + sqrt(1 - alpha_bar) * noise
    return np.sqrt(alpha_bar) * x0 + np.sqrt(1 - alpha_bar) * noise

# 역방향 프로세스 시뮬레이션 (간이 가짜 Denoising 모델 실행)
# 가짜 신경망: 노이즈 벡터의 크기와 방향을 점차 데이터 원형으로 유도


def simulate_denoising(t_target):
    # t=99(완전노이즈)에서 시작하여 t_target까지 거슬러 내려오는 궤적 생성
    noise = np.random.randn(*x0.shape) * 1.5
    current_x = get_forward_sample(x0, 99, noise)  # Start point: x_99

    # 99 -> t_target까지 루프
    for step in range(99, t_target - 1, -1):
        if step == 0:
            return x0
        alpha_bar = alphas_cumprod[step-1]

        # 가짜 디노이징 모델 연산: 원본 데이터 방향으로 복원 벡터 유도
        # 실제 역방향 확률 샘플링 메커니즘 간이 묘사
        direction_to_orig = x0 - current_x
        lambda_t = 0.08  # 복원 방향 반영비
        random_step_noise = np.random.randn(*x0.shape) * 0.06

        # 이전 단계 복원
        current_x = current_x + lambda_t * direction_to_orig + random_step_noise

    return current_x

# 시각화 함수


def update_diffusion_plot(t, process_mode):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_facecolor('#141416')
    fig.patch.set_facecolor('#0a0a0c')

    # 고정 노이즈 생성
    np.random.seed(42)
    static_noise = np.random.randn(*x0.shape) * 1.2

    if process_mode == 'Forward (Noising: x0 -> xT)':
        samples = get_forward_sample(x0, t, static_noise)
        title_str = f"Forward Process (Noising Step t = {t})"
        point_color = '#e91e63'
    else:
        # 역방향 복원 과정 시뮬레이션 실행 (t=99에서 t_target=t까지 거슬러 내려감)
        samples = simulate_denoising(t)
        title_str = f"Reverse Process (Denoising Step t = {t})"
        point_color = '#00e5ff'

    ax.scatter(samples[:, 0], samples[:, 1], color=point_color,
               s=25, alpha=0.8, edgecolor='black', linewidth=0.5)
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.tick_params(colors='white')
    ax.grid(True, color='#ffffff', alpha=0.05)

    ax.set_title(title_str, color='white', fontsize=14, pad=10)
    plt.show()


# 슬라이더 및 드롭다운 생성
t_slider = widgets.IntSlider(value=0, min=0, max=99, step=1, description='Time Step t:',
                             style={'description_width': 'initial'}, layout=widgets.Layout(width='45%'))
mode_select = widgets.Dropdown(options=['Forward (Noising: x0 -> xT)', 'Reverse (Denoising: xT -> x0)'],
                               value='Forward (Noising: x0 -> xT)', description='Process:',
                               style={'description_width': 'initial'}, layout=widgets.Layout(width='45%'))

ui_diff = widgets.HBox([t_slider, mode_select], layout=widgets.Layout(
    justify_content='center', gap='15px'))
out_diff = widgets.interactive_output(
    update_diffusion_plot, {
        't': t_slider, 'process_mode': mode_select})

title_diff = widgets.HTML("""
<div style="background: linear-gradient(135deg, #263238, #37474f); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">Denoising Diffusion Probabilistic Simulator</h3>
    <p style="color: #cfd8dc; margin: 5px 0 0 0; font-size: 13px;">Forward 과정을 거치며 흩어진 완전 노이즈 상태에서 서서히 하트 모양을 복원해 가는 과정을 감상해 보세요.</p>
</div>
""")

display(title_diff, ui_diff, out_diff)
```

---

## Section 21: 현대 상용 폐쇄형 LLM (Proprietary Commercial LLMs)

> **💡 핵심 요약:** OpenAI GPT-4o, o1의 추론(Reasoning/Reinforcement Learning CoT) 아키텍처, Google Gemini 1.5의 네이티브 멀티모달 및 200만 토큰 컨텍스트 윈도우, Anthropic Claude 3.5 Sonnet의 코딩 및 프롬프트 최적화 분석.

* **등장 배경 및 개념:** 트랜스포머의 스케일링 법칙(Scaling Law)을 기초로 초거대 규모 매개변수를 구축한 후 인간 피드백 기반 강화학습(RLHF) 및 정렬 튜닝을 통해 가다듬은, 빅테크 독점 형태의 API 상용 유료 서비스 모델들이다.
* **이전 한계 극복 방법:** 일반적 예측 성능을 대폭 넘어 고수준 추론, 멀티턴 코딩 리팩토링, 전문 논문 검토 및 고난이도 도메인 결합 판단을 수행한다. 특히 <b>OpenAI o1</b>은 실시간 추론 시 생각의 고리(CoT, Chain-of-Thought) 생성을 강화학습(RL) 메커니즘과 강하게 결합하여 사람이 인지적으로 고민하듯 중간 검증 단계를 자율 반복하며 최종 최적의 연역 추론을 구현한다. <b>Gemini 1.5</b>는 구조화된 아텐션 효율화를 극대화하여 200만 토큰의 초장문 컨텍스트 윈도우 내에서 완벽한 Needles in a Haystack 탐색을 완료해낸다.
* **해당 모델의 한계점:** 기밀 데이터 오염 및 노출 리스크가 있어 기업 내부 서빙에 저항이 있고, 대규모 상용 서비스 전개 시 토큰 처리 비용이 큰 예산 지출을 형성한다. 또한 가중치를 직접 다운로드할 수 없어 임의 파인튜닝과 도메인 고정이 불가능한 완벽한 외부 블랙박스 솔루션이라는 의존성 리스크가 따른다.

```python
# [Code Example] 상용 폐쇄형 LLM API 호출 모의 트레이서 및 비용/레이턴시 시뮬레이션 대시보드
import ipywidgets as widgets
from IPython.display import display, HTML
import json
import time

# 모델 정보 사전 정의 (실제 2026년 기준 현실적인 단가 반영)
model_catalogue = {
    "GPT-4o (OpenAI)": {
        "input_cost_per_m": 5.0,
        "output_cost_per_m": 15.0,
        "base_latency": 1.2,
        "latency_per_token": 0.015,
        "description": "올라운더 네이티브 멀티모달 모델. 비전 및 코딩, 논리 텍스트 출력의 빠른 반응 속도.",
        "reasoning": False
    },
    "GPT-o1 (OpenAI Reasoning)": {
        "input_cost_per_m": 15.0,
        "output_cost_per_m": 60.0,
        "base_latency": 4.5,  # CoT 생각 고리로 인한 기본 대기 지연 시뮬레이션
        "latency_per_token": 0.025,
        "description": "추론형 언어 모델. 응답 전에 깊이 있는 논리 경로(CoT)를 반복하여 최고난도 수학/코딩 해결.",
        "reasoning": True
    },
    "Claude 3.5 Sonnet (Anthropic)": {
        "input_cost_per_m": 3.0,
        "output_cost_per_m": 15.0,
        "base_latency": 1.5,
        "latency_per_token": 0.012,
        "description": "최상급 코드 설계 및 복잡한 지시문 이행 정확도를 지닌 소프트웨어 엔지니어링 최적화 모델.",
        "reasoning": False
    },
    "Gemini 1.5 Pro (Google)": {
        "input_cost_per_m": 1.25,
        "output_cost_per_m": 5.0,
        "base_latency": 1.8,
        "latency_per_token": 0.018,
        "description": "200만 대용량 컨텍스트 윈도우 탑재. 엄청난 양의 내부 자료 및 긴 비디오 분석 특화.",
        "reasoning": False
    }
}

# 인터랙티브 위젯들
txt_system = widgets.Textarea(value="You are a senior python developer.", placeholder="System Prompt",
                              description="System Prompt:", layout=widgets.Layout(width='95%', height='60px'))
txt_user = widgets.Textarea(value="Write a function to perform fast Fourier transform.", placeholder="User Prompt",
                            description="User Prompt:", layout=widgets.Layout(width='95%', height='60px'))
sel_model = widgets.Dropdown(options=list(model_catalogue.keys()), value='GPT-4o (OpenAI)',
                             description='Model Option:', layout=widgets.Layout(width='95%'))
sld_out_len = widgets.IntSlider(value=350, min=50, max=1000, step=50, description='Max Output:',
                                layout=widgets.Layout(width='95%'))
btn_mock = widgets.Button(description="Execute API Request", button_style='primary', icon='send',
                          layout=widgets.Layout(width='95%', margin='10px 0px'))

out_api = widgets.Output()


def run_mock_api(b):
    with out_api:
        out_api.clear_output()
        model_name = sel_model.value
        m_info = model_catalogue[model_name]

        # 글자 길이 비례 가상 토큰 수 계산
        sys_tokens = len(txt_system.value.split()) * 1.3
        usr_tokens = len(txt_user.value.split()) * 1.3
        in_tokens = int(sys_tokens + usr_tokens)
        out_tokens = sld_out_len.value

        # 요금 계산
        in_cost = (in_tokens / 1_000_000) * m_info["input_cost_per_m"]
        out_cost = (out_tokens / 1_000_000) * m_info["output_cost_per_m"]
        total_cost = in_cost + out_cost

        # 가상 레이턴시 생성
        calc_latency = m_info["base_latency"] + \
            (out_tokens * m_info["latency_per_token"])

        # 가상 API JSON 리퀘스트 페이로드
        req_payload = {
            "model": model_name.split()[0].lower(),
            "messages": [
                {"role": "system", "content": txt_system.value},
                {"role": "user", "content": txt_user.value}
            ],
            "temperature": 0.7,
            "max_tokens": out_tokens
        }

        # 생각 고리 출력 여부 결정
        reasoning_html = ""
        if m_info["reasoning"]:
            reasoning_html = f"""
            <div style="background-color: #2b2b36; border-left: 4px solid #ffab40; padding: 10px; margin: 10px 0; border-radius: 4px;">
                <span style="color: #ffab40; font-weight: bold;">🧠 o1 Reasoning Path (Thought Process):</span>
                <ul style="color: #d1d1e0; font-size: 12px; margin: 5px 0 0 15px; padding: 0;">
                    <li>Analyzing requested FFT task complexity. (0.8s)</li>
                    <li>Identifying optimum algorithmic approach (Cooley-Tukey Radix-2). (1.2s)</li>
                    <li>Formulating Python implementation code structures. (1.5s)</li>
                    <li>Verifying code completeness and constraints checking. (1.0s)</li>
                </ul>
            </div>
            """

        display_html = f"""
        <div style="background-color: #1e1e2f; padding: 20px; border-radius: 8px; border: 1px solid #3d3d5c; font-family: 'Consolas', monospace; color: #f8f8f2;">
            <div style="border-bottom: 2px solid #3d3d5c; padding-bottom: 10px; margin-bottom: 15px; display: flex; justify-content: space-between;">
                <span style="color: #50fa7b; font-weight: bold;">⚡ API Status: 200 OK</span>
                <span style="color: #8be9fd;">Latency: {calc_latency:.2f}s</span>
            </div>

            <table style="width: 100%; border-collapse: collapse; margin-bottom: 15px; font-size: 13px; color: #f8f8f2;">
                <tr style="border-bottom: 1px solid #282a36;">
                    <td style="padding: 5px; font-weight: bold; color: #ff79c6;">Selected Model</td>
                    <td style="padding: 5px;">{model_name}</td>
                </tr>
                <tr style="border-bottom: 1px solid #282a36;">
                    <td style="padding: 5px; font-weight: bold; color: #ff79c6;">Usage Tokens</td>
                    <td style="padding: 5px;">Input: {in_tokens} tokens | Output: {out_tokens} tokens</td>
                </tr>
                <tr style="border-bottom: 1px solid #282a36;">
                    <td style="padding: 5px; font-weight: bold; color: #ff79c6;">Total Cost</td>
                    <td style="padding: 5px; color: #f1fa8c; font-weight: bold;">${total_cost:.5f}</td>
                </tr>
            </table>

            {reasoning_html}

            <div style="background-color: #282a36; padding: 12px; border-radius: 5px; margin-bottom: 15px; max-height: 150px; overflow-y: auto;">
                <span style="color: #6272a4;">// Request Payload (JSON)</span>
                <pre style="margin: 5px 0 0 0; font-size: 11px; color: #a4b9df; white-space: pre-wrap;">{json.dumps(req_payload, indent=2)}</pre>
            </div>

            <div style="background-color: #0c0d14; padding: 15px; border-radius: 5px; border: 1px solid #2e3047;">
                <span style="color: #ff79c6; font-weight: bold;">[Mock Model Output Response]</span>
                <p style="margin: 8px 0 0 0; color: #f8f8f2; font-size: 13px; line-height: 1.6;">
                    Here is a fast implementation of the Cooley-Tukey Radix-2 FFT algorithm in Python:<br/><br/>
                    <code style="color: #50fa7b; font-size: 12px;">
                    def fft(x):<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;N = len(x)<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;if N &lt;= 1: return x<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;even = fft(x[0::2])<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;odd = fft(x[1::2])<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;T = [np.exp(-2j * np.pi * k / N) * odd[k] for k in range(N // 2)]<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;return [even[k] + T[k] for k in range(N // 2)] + [even[k] - T[k] for k in range(N // 2)]
                    </code>
                </p>
            </div>
        </div>
        """
        display(HTML(display_html))


btn_mock.on_click(run_mock_api)

# UI 레이아웃 조립
ui_api = widgets.VBox([
    widgets.HBox([sel_model, sld_out_len]),
    txt_system,
    txt_user,
    btn_mock
], layout=widgets.Layout(align_items='center', border='2px solid #5c6bc0', border_radius='8px', padding='10px', background='#16192b'))

title_api = widgets.HTML("""
<div style="background: linear-gradient(135deg, #1a237e, #3f51b5); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">Proprietary LLM API Trace Dashboard</h3>
    <p style="color: #c5cae9; margin: 5px 0 0 0; font-size: 13px;">모델 간 토큰 과금 정책, 레이턴시 병목 구조 및 o1의 생각 고리 생성 메커니즘을 상세히 시뮬레이션합니다.</p>
</div>
""")

display(title_api, ui_api, out_api)
```

---

## Section 22: 오픈 가중치 언어 모델 (Open-weights LLMs)

> **💡 핵심 요약:** Meta LLaMA 3.1/3.2, Google Gemma 2, Mistral MoE 등 공개 가중치 모델의 최적화 핵심(RoPE 위치 인코딩, GQA 그룹 쿼리 어텐션, Sparse MoE 등).

* **등장 배경 및 개념:** 상용 폐쇄형 모델의 완전한 독점과 고비용, 데이터 보안 유출 문제를 우려한 글로벌 오픈소스 개발 생태계 및 경쟁 테크 기업들이 사전 학습된 언어 모델 가중치 매개변수를 완전히 오픈하여 누구나 직접 로컬에서 소유 및 커스텀 미세조정(Fine-Tuning) 가능하도록 배포한 흐름이다.
* **이전 한계 극복 방법:** 소형 매개변수 스케일(1B ~ 8B 등) 내에서 성능을 극대화하기 위해 다각적 구조 최적화 기법을 이식했다. <b>RoPE(Rotary Position Embedding)</b>를 이용하여 절대 위치 인덱싱 대신 쿼리와 키 벡터 간의 기하 회전 변환으로 상대 위치 거리를 유연하게 파악하며, <b>GQA(Grouped-Query Attention)</b>를 적용해 키-값 헤드 수를 축약함으로써 대형 추론 서빙의 아킬레스건인 KV 캐시의 메모리 입출력 대역 병목을 크게 완화했다.
* **해당 모델의 한계점:** 온프레미스로 직접 돌리기 위한 GPU 고용량 VRAM 장비 비용이 추가 수반되며, 메모리 축약을 목표로 가중치를 4비트 등으로 극히 압축한 양자화(Quantization) 모델들은 파라미터 정보 유실로 복잡한 컨텍스트 내 은유나 미세 상식 검증 영역에서 응답 왜곡을 보일 수 있다.

```python
# [Code Example] Hugging Face transformers 기반 초경량 Qwen2.5-0.5B 온디바이스 로컬 모델 구동기
import torch
import time
import os
import ipywidgets as widgets
from IPython.display import display, HTML

# Colab 환경에서 transformers가 미설치된 경우를 방지하여 안내 설치 진행 코드 포함
try:
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer
except ImportError:
    print("[SYSTEM] transformers 라이브러리가 존재하지 않아 설치를 시도합니다...")
    os.system("pip install -q transformers accelerate")
    from transformers import AutoModelForCausalLM, AutoTokenizer

# 초경량 모델 가중치 주소 정의 (0.5B 크기로 Colab CPU에서 15초 내 로드 및 빠른 실행 보장)
MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"

model = None
tokenizer = None

# UI 구성요소
txt_input_llm = widgets.Text(value="Explain what a neural network is in 2 sentences.",
                             placeholder="Type query to local LLM...", description="Prompt:",
                             layout=widgets.Layout(width='80%'))
btn_generate_llm = widgets.Button(description="Local Generate", button_style='success', icon='cogs',
                                  layout=widgets.Layout(width='18%'))
out_local_llm = widgets.Output()


def load_model_if_needed():
    global model, tokenizer
    if model is None or tokenizer is None:
        # 하드웨어 감지
        device = "cuda" if torch.cuda.is_available() else "cpu"
        # 토크나이저 및 모델 다운로드 & 캐싱
        tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_ID, torch_dtype=torch.float32)
        model.to(device)
    return model, tokenizer


def run_local_generation(b):
    with out_local_llm:
        out_local_llm.clear_output()
        display(HTML("<p style='color: #ffb74d;'>⏳ Loading weight files & setting up model pipeline (Wait for a moment)...</p>"))

        t_start_load = time.time()
        try:
            local_model, local_tokenizer = load_model_if_needed()
            load_duration = time.time() - t_start_load

            device = "cuda" if torch.cuda.is_available() else "cpu"
            prompt = txt_input_llm.value

            # 대화 포맷 구조 적용 (Qwen Instruct 형식)
            messages = [{"role": "user", "content": prompt}]
            text = local_tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True)

            # 입력 토큰화
            model_inputs = local_tokenizer(
                [text], return_tensors="pt").to(device)
            input_length = model_inputs.input_ids.shape[1]

            # 텍스트 실시간 추론 진행
            out_local_llm.clear_output()
            display(
                HTML("<p style='color: #00e5ff;'>⚙️ Local CPU/GPU processing generation query...</p>"))

            t_gen_start = time.time()
            generated_ids = local_model.generate(
                **model_inputs,
                max_new_tokens=150,
                do_sample=True,
                temperature=0.7,
                pad_token_id=local_tokenizer.eos_token_id
            )
            gen_duration = time.time() - t_gen_start

            # 출력 토큰 복원
            generated_ids = [
                output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
            ]
            response = local_tokenizer.batch_decode(
                generated_ids, skip_special_tokens=True)[0]

            # 생성 지표 계산
            tokens_generated = len(generated_ids[0])
            tps = tokens_generated / gen_duration if gen_duration > 0 else 0

            # 아름다운 리소스 카드 생성
            report_html = f"""
            <div style="background-color: #171821; padding: 18px; border-radius: 8px; border: 1.5px solid #00c853; font-family: sans-serif; color: #ffffff;">
                <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #2c3e50; padding-bottom: 8px; margin-bottom: 12px;">
                    <h4 style="color: #00e676; margin: 0;">🌐 Qwen2.5-0.5B-Instruct Local Inference Report</h4>
                    <span style="font-size: 11px; background-color: #2e7d32; padding: 3px 8px; border-radius: 12px; color: white;">Device: {device.upper()}</span>
                </div>
                <div style="margin-bottom: 12px; font-size: 13px; line-height: 1.5;">
                    <strong style="color: #8be9fd;">Prompt:</strong> {prompt}<br/>
                    <strong style="color: #ff79c6;">Generated Text:</strong>
                    <p style="background-color: #0e0f14; padding: 12px; border-radius: 5px; margin: 5px 0; color: #f8f8f2; border: 1px solid #252839; white-space: pre-wrap;">{response}</p>
                </div>
                <div style="display: flex; gap: 20px; font-size: 11px; color: #a9b7c6;">
                    <span>⏱️ Setup Time: {load_duration:.2f}s (first-time cached)</span>
                    <span>⚡ Generation Speed: {tps:.1f} tokens/s</span>
                    <span>🔢 Output: {tokens_generated} tokens</span>
                </div>
            </div>
            """
            display(HTML(report_html))

        except Exception as e:
            display(
                HTML(
                    f"<p style='color: #ff5252;'>❌ Error occurred during local inference: {
                        str(e)}</p>"))


btn_generate_llm.on_click(run_local_generation)

# 레이아웃 조립
ui_local_llm = widgets.VBox([
    widgets.HBox([txt_input_llm, btn_generate_llm], layout=widgets.Layout(
        width='98%', justify_content='space-between')),
    out_local_llm
], layout=widgets.Layout(border='2px solid #00c853', border_radius='8px', padding='10px', background='#101a12'))

title_local_llm = widgets.HTML("""
<div style="background: linear-gradient(135deg, #1b5e20, #00c853); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">Open-Weights Local LLM Playground</h3>
    <p style="color: #e8f5e9; margin: 5px 0 0 0; font-size: 13px;">경량 Qwen2.5-0.5B 가중치를 가져와 다운타임이나 API 외부 연동 없이 본인의 CPU 장치로 독자 실행합니다.</p>
</div>
""")

display(title_local_llm, ui_local_llm)
```

---

## Section 23: LLM의 실용적 진화 - 검색 증강 생성 및 에이전트 (RAG & AI Agents)

> **💡 핵심 요약:** 외부 지식 베이스(Vector DB)를 연동하여 모델의 할루시네이션(Hallucination)을 줄이는 <b>RAG(Retrieval-Augmented Generation)</b>와, 목표 달성을 위해 도구(Tools)를 자율 호출하고 계획을 수립하는 **AI Agent(ReAct, Tool-use)** 패러다임.

* **등장 배경 및 개념:** 대규모 언어 모델이 학습한 기억은 시간이 흐름에 따라 고착(Knowledge Cutoff)되어 최신 사실 파악에 취약하고 내부 데이터나 기밀 지식을 전혀 이해하지 못하며, 존재하지 않는 사실을 그럴듯하게 날조하는 환각(Hallucination) 현상이 발생한다. 또한 수동적인 입력-출력 관계를 탈피하고 복합적인 문제를 스스로 판단하여 해결하기 위해 API 등 외부 시스템과 접목할 수 있는 행동 메커니즘 설계의 필요성이 급부상했다.
* **이전 한계 극복 방법:** <b>RAG</b>는 사용자의 검색 쿼리에 대응해 유사도가 높은 외부 원천 도큐먼트를 신속히 인덱싱하고(Vector DB), 검색된 객체(Context)와 함께 최종 결합 프롬프트를 조립하여 모델에 공급한다. 이를 통해 거짓 사실 생성을 원천 방어하고 답변의 출처 투명성을 제공한다. <b>AI Agent</b>는 사용자 목표를 수행하기 위해 스스로 필요한 도구 종류를 파악한 뒤(Action), 실행 파라미터를 조립해 호출(Tool Call)하여 결과값을 피드백받아(Observation) 자신의 사고 과정을 계속 고쳐 나가는 **ReAct(Reason-Act-Observe)** 루프를 자율 수행한다.
* **해당 모델의 한계점:** RAG 구현 시 문서 검색 엔진 성능이 부실해 질문과 무관한 정보를 밀어 넣으면 모델 답변 오염이 가속화되며, 에이전트 계열은 도구 호출 과정에서 잘못된 루프에 진입하거나 고비용 API를 남용할 수 있고, 실행 권한 격리(Sandboxing)가 없을 때 파괴적인 시스템 오동작을 일으킬 물리적 안전 우려가 상존한다.

```python
# [Code Example] BoW 문서 유사도 매칭을 활용한 벡터 DB 및 RAG(검색 증강 생성) 프롬프트 가시 시뮬레이션
import ipywidgets as widgets
from IPython.display import display, HTML
import numpy as np

# 가상 지식 데이터베이스 (Knowledge KB Corpus)
corpus_db = [
    {
        "id": "doc_1",
        "topic": "트랜스포머 (Transformer)",
        "content": "트랜스포머 아키텍처는 2017년 구글(Google) 연구진이 개발한 딥러닝 모델로, 순환 구조를 전면 배제하고 자가 어텐션(Self-Attention)에만 기반하여 문장의 맥락 관계를 병렬로 고속 연산하도록 돕습니다."
    },
    {
        "id": "doc_2",
        "topic": "서포트 벡터 머신 (SVM)",
        "content": "서포트 벡터 머신(SVM)은 기계학습 분류 알고리즘 중 하나로, 클래스 데이터를 구분하기 위해 서로 다른 클래스 간의 최단 거리를 갖는 지지 벡터들 사이의 여유 폭(Margin)을 최대화하는 최적 초평면(Hyperplane)을 설정합니다."
    },
    {
        "id": "doc_3",
        "topic": "이순신 장군과 한산도 대첩",
        "content": "조선 중기의 수군 제독 이순신 장군은 임진왜란 중 1592년 한산도 앞바다에서 적선들을 바다 가운데로 유인해 학이 날개를 펼친 모양으로 감싸 안아 포위 섬멸하는 학익진(鶴翼陣) 전술을 펼쳐 왜군 함대를 궤멸시켰습니다."
    }
]

# 코사인 유사도 연산을 위한 초간단 Bag-of-Words(BoW) 생성 함수


def calculate_bow_cosine(query, doc_text):
    # 특수문자 제거 및 토큰화
    q_words = set(query.lower().replace("?", "").replace(".", "").split())
    d_words = set(doc_text.lower().replace(".", "").replace(",", "").split())

    vocab = list(q_words.union(d_words))
    if not vocab:
        return 0.0

    # 빈도 벡터 생성
    q_vector = np.array([1 if token in q_words else 0 for token in vocab])
    d_vector = np.array([1 if token in d_words else 0 for token in vocab])

    # 코사인 유사도 = (A dot B) / (||A|| * ||B||)
    dot_val = np.dot(q_vector, d_vector)
    norm_q = np.linalg.norm(q_vector)
    norm_d = np.linalg.norm(d_vector)

    if norm_q == 0 or norm_d == 0:
        return 0.0
    return dot_val / (norm_q * norm_d)


# UI 구성요소
txt_query = widgets.Text(value="학익진 전술은 이순신 장군이 어떻게 사용했어?",
                         placeholder="질문을 입력하세요...", description="질의 입력:",
                         layout=widgets.Layout(width='80%'))
btn_rag = widgets.Button(description="RAG Pipeline Run", button_style='info', icon='search',
                         layout=widgets.Layout(width='18%'))
out_rag = widgets.Output()


def execute_rag_pipeline(b):
    with out_rag:
        out_rag.clear_output()
        query = txt_query.value

        # 1. Retrieval (검색 단계)
        similarities = []
        for doc in corpus_db:
            sim = calculate_bow_cosine(query, doc["content"])
            similarities.append((sim, doc))

        # 유사도 정렬
        similarities.sort(key=lambda x: x[0], reverse=True)
        top_sim, top_doc = similarities[0]

        # 2. Augmentation (프롬프트 합성 단계)
        rag_prompt = f"""[System Context]
아래 제공된 [참고 문서]의 팩트 및 정보에만 근거하여 사용자 질문에 정직하게 한국어로 답하십시오. 참고 문서에 없는 가짜 지식을 날조해서 답변해선 안 됩니다.

[참고 문서]
제목: {top_doc['topic']}
본문: {top_doc['content']}

[질문]
{query}

[답변]
"""
        # 3. Generation (생성 단계: 경량 Qwen 모델 연동 혹은 로컬 백업 로직 수행)
        # 로컬 Qwen이 로딩되어 있다면 그것을 사용하여 생성, 없다면 가상 생성으로 Fallback
        global model, tokenizer
        response_text = ""
        used_local_llm = False

        if model is not None and tokenizer is not None:
            try:
                device = "cuda" if torch.cuda.is_available() else "cpu"
                inputs = tokenizer(
                    [rag_prompt], return_tensors="pt").to(device)

                with torch.no_grad():
                    generated_ids = model.generate(
                        **inputs,
                        max_new_tokens=150,
                        do_sample=False,
                        pad_token_id=tokenizer.eos_token_id
                    )
                # 프롬프트 부분 슬라이싱
                generated_ids = [out_ids[len(in_ids):] for in_ids, out_ids in zip(
                    inputs.input_ids, generated_ids)]
                response_text = tokenizer.batch_decode(
                    generated_ids, skip_special_tokens=True)[0]
                used_local_llm = True
            except Exception:
                pass

        if not used_local_llm:
            # Fallback Mock RAG Generation: 코사인 유사도 매칭이 잘 된 경우 해당 내용 요약 텍스트 공급
            if top_sim > 0.1:
                response_text = f"[Fallback Answer - Vector DB Match Ratio {
                    top_sim *
                    100:.1f}%] {
                    top_doc['content']} 따라서 질문하신 내용에 따르면, 해당 아키텍처나 인물의 핵심 팩트는 검색 결과에 기재된 바와 같습니다."
            else:
                response_text = "[Fallback Answer] 매칭되는 지식 베이스가 부족하여 정확한 답변을 유도하지 못했습니다. (환각 방지 팩트체크 위반 경고)"

        # 리포팅 UI 렌더링
        rag_report_html = f"""
        <div style="background-color: #0f172a; padding: 20px; border-radius: 8px; border: 1.5px solid #06b6d4; font-family: sans-serif; color: #ffffff; line-height: 1.6;">
            <div style="border-bottom: 2px solid #1e293b; padding-bottom: 8px; margin-bottom: 15px; display: flex; justify-content: space-between;">
                <span style="color: #06b6d4; font-weight: bold; font-size: 15px;">🔍 Step 1: Retrieval Vector Matcher</span>
                <span style="color: #38bdf8; font-size: 12px;">Top 1 Similarity Score: {top_sim:.3f}</span>
            </div>

            <div style="background-color: #1e293b; padding: 12px; border-radius: 6px; margin-bottom: 15px; font-size: 13px;">
                <strong style="color: #38bdf8;">[Selected Knowledge Base Document]</strong><br/>
                <span style="font-weight: bold; color: #e2e8f0;">{top_doc['topic']}</span> - {top_doc['content']}
            </div>

            <div style="border-bottom: 2px solid #1e293b; padding-bottom: 8px; margin-bottom: 15px;">
                <span style="color: #06b6d4; font-weight: bold; font-size: 15px;">📝 Step 2: Prompt Synthesizer</span>
            </div>
            <pre style="background-color: #020617; padding: 10px; border-radius: 5px; color: #94a3b8; font-size: 11px; font-family: monospace; white-space: pre-wrap; margin-bottom: 15px;">{rag_prompt}</pre>

            <div style="border-bottom: 2px solid #1e293b; padding-bottom: 8px; margin-bottom: 15px; display: flex; justify-content: space-between;">
                <span style="color: #06b6d4; font-weight: bold; font-size: 15px;">🤖 Step 3: LLM Generation</span>
                <span style="color: #10b981; font-size: 11px;">RAG Model Source: {'Qwen2.5-0.5B-Local' if used_local_llm else 'Dynamic Fallback Engine'}</span>
            </div>
            <div style="background-color: #0c0d14; padding: 15px; border-radius: 6px; border: 1px solid #1e293b;">
                <p style="margin: 0; color: #34d399; font-size: 14px; font-weight: bold;">[Augmented LLM Response]</p>
                <p style="margin: 8px 0 0 0; color: #f8fafc; font-size: 13px;">{response_text}</p>
            </div>
        </div>
        """
        display(HTML(rag_report_html))


btn_rag.on_click(execute_rag_pipeline)

# 레이아웃 구성
ui_rag = widgets.VBox([
    widgets.HBox([txt_query, btn_rag], layout=widgets.Layout(
        width='98%', justify_content='space-between')),
    out_rag
], layout=widgets.Layout(border='2px solid #06b6d4', border_radius='8px', padding='10px', background='#09141f'))

title_rag = widgets.HTML("""
<div style="background: linear-gradient(135deg, #006064, #00838f); padding: 15px; border-radius: 8px; text-align: center; margin-bottom: 10px;">
    <h3 style="color: white; margin: 0; font-family: 'Helvetica Neue', sans-serif;">Search-Augmented Generation (RAG) Architecture Simulator</h3>
    <p style="color: #e0f7fa; margin: 5px 0 0 0; font-size: 13px;">질문과 가장 유사도가 높은 Local KB 정보를 추출하고 최종 프롬프트를 조립하여 거짓(환각) 없는 신뢰 답변을 합성합니다.</p>
</div>
""")

display(title_rag, ui_rag)
```

