# 컴퓨터 과학으로 본 AI 기술의 진화와 계보

> **💡 가이드:** 이 마크다운 문서는 Google Colab에서 직접 텍스트 셀과 코드 셀로 분리하여 사용할 수 있도록 구성되었습니다. 각 `Section`은 텍스트 셀에, `Code Example`은 코드 셀에 붙여넣어 실습 및 강의 자료로 활용해 보세요.

---

## Section 1: AI의 태동 (1950년대) - 기초 개념과 이론의 등장

> **💡 핵심 요약:** AI 개념의 태동기로서 기계가 지능을 가질 수 있는가에 대한 철학적·수학적 논의의 시작. 앨런 튜링의 모방 게임(튜링 테스트)과 머신러닝의 이론적 모태인 '어린아이 기계', 그리고 학문으로서의 AI가 탄생한 다트머스 회의를 중심으로 기틀이 마련됨.

### 📌 주요 역사적 이정표 및 개념 요약
| 구분 | 핵심 내용 | 역사적 의의 | 관련 인물/사건 |
| :--- | :--- | :--- | :--- |
| **튜링 테스트** | 질문자가 보지 못하는 상태에서 인간/기계와 텍스트로 대화하여 분별 불가성 측정 | 지능의 기준을 철학적 정의가 아닌 행동주의적 평가로 치환 | 앨런 튜링 (1950년) |
| **어린아이 기계** | 백지상태의 단순한 기계에서 경험(상벌)을 통해 복잡한 지능으로 발전 | 지도 학습 및 강화 학습 등 현대 기계 학습 아키텍처의 이론적 모태 | 앨런 튜링 (1950년) |
| **다트머스 회의** | "인공지능(Artificial Intelligence)" 용어의 공식 사용 및 연구 아젠다 수립 | 학문 분야로서의 공식 출범 및 뇌/신경망 연산 연구 로드맵 구상 | 존 매카시, 마빈 민스키 등 (1956년) |

* **1.1 튜링 테스트와 디지털 컴퓨터:**
  * **개념 및 등장 배경:** 앨런 튜링은 1950년 논문 *"Computing Machinery and Intelligence"*에서 "기계가 생각할 수 있는가?"라는 모호한 질문 대신, 질문자가 텍스트 대화만으로 상대가 인간인지 기계인지 구별해내는 **모방 게임(Imitation Game)**을 지능의 판별 기준으로 제안함.
  * **이론적 한계:** 튜링 테스트는 지능의 본질적인 이해나 의식의 유무보다는 겉으로 드러나는 행동주의적 모방에 치우쳐 있어, 훗날 '존 설의 중국어 방(Chinese Room)'과 같은 논리적 비판을 마주하게 됨.
* **1.2 '어린아이 기계 (Child Machine)'의 제안:**
  * **개념 및 등장 배경:** 완벽히 성숙한 인간의 두뇌를 기계에 직접 프로그래밍하여 이식하려는 시도는 극도로 어렵다고 봄. 그 대안으로 튜링은 아직 교육받지 않은 백지상태의 **어린아이 기계(Child Machine)**를 만들고, 외부로부터 적절한 보상(Reward)과 징계(Punishment)를 가해 학습을 유도하는 방식을 고안함.
  * **현대 학습 기법과의 연결:** 이는 현대 기계 학습의 핵심인 손실 함수(Loss Function) 최적화 및 강화 학습(Reinforcement Learning)의 시행착오(Trial and Error) 기반 학습 방식과 이론적으로 직결됨.
* **1.3 다트머스 회의와 인공지능 학문의 탄생:**
  * **개념 및 등장 배경:** 1956년 여름, 존 매카시(John McCarthy), 마빈 민스키(Marvin Minsky), 클로드 섀넌(Claude Shannon) 등 수학자 및 컴퓨터 과학자들이 다트머스 대학에 모여 공동 연구 세미나를 개최하며 **"인공지능(Artificial Intelligence, AI)"**이라는 용어를 공식적으로 명명하고 독자적인 학문 분야로 출범시킴.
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
input_box = widgets.Text(placeholder="여기에 질문을 입력하세요 (예: 안녕)", layout=widgets.Layout(width='78%'))
send_button = widgets.Button(description="보내기", button_style='info', layout=widgets.Layout(width='20%'))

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
display(widgets.HBox([input_box, send_button], layout=widgets.Layout(justify_content='center', margin='10px 0')))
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
    if score == 10: return score - depth
    if score == -10: return score + depth
    if not any(x == 0 for x in board): return 0
    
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
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # 가로
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # 세로
        [0, 4, 8], [2, 4, 6]             # 대각선
    ]
    for p in win_patterns:
        s = board[p[0]] + board[p[1]] + board[p[2]]
        if s == 3: return 10    # 플레이어 O 승리
        if s == -3: return -10  # AI X 승리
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
                
    search_logs.append(f"🎯 [최적 수 선정] 계산 완료! 가장 유리한 위치: 칸 {best_move} (예상 점수 {best_val})")
    return best_move, search_logs

# UI 컴포넌트 선언
log_output = widgets.Output()
status_output = widgets.Output()

buttons = []
for idx in range(9):
    btn = widgets.Button(description="", layout=widgets.Layout(width='80px', height='80px', margin='4px'))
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
    if game_over: return
    
    with status_output:
        status_output.clear_output(wait=True)
        display(HTML("<div style='color: #64748b; font-style: italic; text-align: center;'>🤖 AI가 탐색 공간의 최적 수 계산 중...</div>"))
        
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
            display(HTML("<div style='color: #1e3a8a; text-align: center; font-weight: 600;'>🟢 플레이어 차례입니다. 빈칸을 클릭하세요.</div>"))

def make_click_handler(index):
    def on_click(b):
        global game_over
        if board[index] != 0 or game_over: return
        board[index] = 1
        update_ui_states()
        if check_game_end(): return
        make_ai_move()
    return on_click

for idx in range(9):
    buttons[idx].on_click(make_click_handler(idx))

reset_btn = widgets.Button(description="게임 초기화", button_style='warning', icon='refresh', layout=widgets.Layout(margin='15px auto'))
def on_reset_click(b):
    global board, game_over
    board = [0] * 9
    game_over = False
    update_ui_states()
    with status_output:
        status_output.clear_output(wait=True)
        display(HTML("<div style='color: #1e3a8a; text-align: center; font-weight: 600;'>🟢 플레이어 차례입니다. 빈칸을 클릭하세요.</div>"))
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
display(widgets.HBox([reset_btn], layout=widgets.Layout(justify_content='center')))
```

---

## Section 3: 기호주의 AI와 지식 기반 전문가 시스템 (1970~1980년대)

> **💡 핵심 요약:** 인간 전문가의 지식을 컴퓨터가 이해할 수 있는 기호와 규칙으로 부호화하여 문제를 해결하는 기호주의 패러다임. 의료 진단 등 특정 기술 분야에서 눈부신 성과를 냈으나, 지식 공학의 병목과 상식 부재, 프레임 문제 등의 딜레마로 한계를 드러냄.

* **3.1 물리적 기호 시스템 가설과 지식 표현:**
  * **기호주의(Symbolic AI):** 인간의 지능이 기호(Symbol)를 논리 규칙으로 조작하는 연산 과정과 같다는 가설. 세상의 지식을 1차 술어 논리나 규칙, 시맨틱 웹 등의 온톨로지(Ontology) 형태로 부호화함.
  * **아키텍처 설계:** 시스템 내부를 전문가의 규칙을 담은 **지식 베이스(Knowledge Base)**와, 이를 가공하여 논리적 결론을 도출하는 **추론 엔진(Inference Engine)**으로 분리하여 구현함.
* **3.2 추론 엔진의 작동 방식 및 전문가 시스템:**
  * **전방향(Forward Chaining) 및 역방향(Backward Chaining) 추론:** 주어진 사실로부터 규칙을 대조해 결론을 유도하거나(전방향), 목표 가설을 설정한 뒤 이를 증명하기 위한 전제 조건들을 역으로 추적함(역방향).
  * **대표적 성과:** 의료 진단 보조 시스템인 **MYCIN**처럼, 특정 협소한 전문 분야(Narrow Domain)에서 명확한 인과관계 추론 경로를 제공하며 실제 전문가 수준의 성능을 입증함.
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
    steps.append(f"🔍 [1단계] 감지된 증상 분석: {', '.join(symptoms) if symptoms else '없음'}")
    
    if not symptoms:
        return None, steps, "증상이 선택되지 않았습니다."
    
    matched_rules = []
    for i, r in enumerate(rules):
        conds = r["conditions"]
        intersection = conds.intersection(symptoms)
        match_ratio = len(intersection) / len(conds)
        steps.append(f"⚙️ [추론 진행] 규칙 {i+1} 검사 ({', '.join(conds)}): 일치 항목 {len(intersection)}/{len(conds)} (일치율 {match_ratio*100:.0f}%)")
        if match_ratio >= 0.6:  # 60% 이상 일치 시 후보군 등록
            matched_rules.append((r, match_ratio))
            
    if not matched_rules:
        steps.append("❌ [결론] 지식 베이스 내에서 일치하는 규칙을 찾지 못했습니다.")
        return None, steps, "알 수 없는 증상군입니다. 일반 내원 진료를 권장합니다."
    
    # 일치율이 가장 높은 규칙 선택
    matched_rules.sort(key=lambda x: x[1], reverse=True)
    best_rule, ratio = matched_rules[0]
    steps.append(f"✅ [결론 도출] 가장 일치율이 높은 규칙 매칭 성공: '{best_rule['diagnosis']}' (일치율 {ratio*100:.0f}%)")
    return best_rule, steps, None

# UI 상태 및 이벤트 처리
output_area = widgets.Output()

# 증상 체크박스 생성
symptom_options = ["발열", "고열", "기침", "인후통", "근육통", "오한", "복통", "구토", "설사", "우하복부 압통"]
checkboxes = [widgets.Checkbox(value=False, description=s, layout=widgets.Layout(width='auto', margin='2px 10px')) for s in symptom_options]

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
display(widgets.HBox([diagnose_btn], layout=widgets.Layout(justify_content='center')))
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
    if path is None: path = [start]
    if visited is None: visited = set()
    if start == target: return path, True
    visited.add(start)
    
    if start in knowledge_rules:
        for parent in knowledge_rules[start]:
            if (path[0], parent) in negations: continue
            if parent not in visited:
                new_path, success = forward_chaining(parent, target, path + [parent], visited)
                if success: return new_path, True
    return path, False

# UI 요소 생성
rule_display = widgets.Output()
infer_output = widgets.Output()

subj_input = widgets.Text(placeholder="예: 소크라테스", description="주어(하위):", layout=widgets.Layout(width='45%'))
obj_input = widgets.Text(placeholder="예: 인간", description="속성(상위):", layout=widgets.Layout(width='45%'))
add_rule_btn = widgets.Button(description="규칙 추가", button_style='info', icon='plus', layout=widgets.Layout(width='90px'))

query_subj = widgets.Text(placeholder="예: 소크라테스", description="주어(A):", layout=widgets.Layout(width='45%'))
query_obj = widgets.Text(placeholder="예: 죽음", description="은(는) B인가?:", layout=widgets.Layout(width='45%'))
query_btn = widgets.Button(description="연역 추론 검증", button_style='primary', icon='cogs', layout=widgets.Layout(width='150px'))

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
        if s not in knowledge_rules: knowledge_rules[s] = set()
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
        chain_visual = " &rarr; ".join([f"<span style='background-color:#e0f2fe; padding:2px 8px; border-radius:4px; font-weight:bold; color:#0369a1;'>{node}</span>" for node in path])
        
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

rule_inputs = widgets.HBox([subj_input, obj_input, add_rule_btn], layout=widgets.Layout(align_items='center', margin='10px 0'))
query_inputs = widgets.HBox([query_subj, query_obj, query_btn], layout=widgets.Layout(align_items='center', margin='10px 0'))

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
w = np.sum((study_hours - x_mean) * (scores - y_mean)) / np.sum((study_hours - x_mean) ** 2)
b = y_mean - w * x_mean

def predict(x):
    pred = w * x + b
    return min(max(pred, 0), 100) # 점수 범위 [0, 100] 제한

# 시각화 함수: matplotlib 차트 생성 후 HTML base64 렌더링
def draw_regression_chart(target_x, target_y):
    import matplotlib.pyplot as plt
    import io
    import base64
    
    plt.figure(figsize=(6, 3.5))
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    
    # 훈련 데이터 산점도
    plt.scatter(study_hours, scores, color='#2563eb', s=60, label='Training Data')
    
    # 회귀선 그리기
    line_x = np.linspace(0, 12, 100)
    line_y = [min(max(w * x + b, 0), 100) for x in line_x]
    plt.plot(line_x, line_y, color='#ef4444', linewidth=2, label='Linear Regression Line')
    
    # 예측 목표 포인트
    plt.scatter([target_x], [target_y], color='#10b981', s=120, zorder=5, label='Your Prediction')
    plt.annotate(f"({target_x}h, {target_y:.1f}pts)", 
                 xy=(target_x, target_y), 
                 xytext=(target_x - 2.5, target_y + 8 if target_y < 80 else target_y - 12),
                 bbox=dict(boxstyle="round,pad=0.3", fc="#e0f2fe", ec="#0284c7", lw=1),
                 weight='bold', fontsize=9)
    
    plt.title("Study Hours vs Exam Score Regression", fontsize=11, fontweight='bold', pad=10)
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
    plt.scatter(scatter_0[:, 0], scatter_0[:, 1], color='#ef4444', edgecolors='k', label='Class 0', s=40)
    plt.scatter(scatter_1[:, 0], scatter_1[:, 1], color='#3b82f6', edgecolors='k', label='Class 1', s=40)
    
    plt.title(f"Decision Tree Boundary (Max Depth: {max_depth})", fontsize=11, fontweight='bold', pad=10)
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
    plt.contourf(xx, yy, Z, levels=[-100, 0, 100], alpha=0.3, cmap=plt.cm.coolwarm)
    plt.contour(xx, yy, Z, colors='k', levels=[-1, 0, 1], alpha=0.8, linestyles=['--', '-', '--'])
    
    plt.scatter(X_svm[y_svm == 0][:, 0], X_svm[y_svm == 0][:, 1], color='#ef4444', edgecolors='k', label='Class 0', s=40)
    plt.scatter(X_svm[y_svm == 1][:, 0], X_svm[y_svm == 1][:, 1], color='#3b82f6', edgecolors='k', label='Class 1', s=40)
    
    sv = clf.support_vectors_
    plt.scatter(sv[:, 0], sv[:, 1], s=100, facecolors='none', edgecolors='#10b981', linewidths=1.5, label='Support Vectors')
    
    plt.title(f"SVM Decision Boundary (C: {C}, Gamma: {gamma})", fontsize=11, fontweight='bold', pad=10)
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
c_slider = widgets.FloatLogSlider(value=1.0, base=10, min=-2, max=3, step=1, description='C (규제강도):', layout=widgets.Layout(width='45%'))
gamma_slider = widgets.FloatLogSlider(value=1.0, base=10, min=-2, max=2, step=0.5, description='Gamma (커널범위):', layout=widgets.Layout(width='45%'))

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
X_cluster, _ = make_blobs(n_samples=150, centers=3, cluster_std=0.8, random_state=101)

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
    new_centroids = np.array([X_cluster[new_labels == i].mean(axis=0) if np.sum(new_labels == i) > 0 else centroids[i] for i in range(k_val)])
    is_converged = np.allclose(centroids, new_centroids) and np.array_equal(labels, new_labels)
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
            plt.scatter(points[:, 0], points[:, 1], color=colors[i % len(colors)], edgecolors='k', alpha=0.6, s=30, label=f"Cluster {i+1}")
        plt.scatter(centroids[i, 0], centroids[i, 1], color=colors[i % len(colors)], marker='X', s=200, edgecolors='k', linewidths=2, zorder=10)
        
    plt.title(f"K-Means Clustering (K: {k_val}, Step: {step_count})", fontsize=11, fontweight='bold', pad=10)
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
k_slider = widgets.IntSlider(value=3, min=2, max=5, step=1, description='K (군집 수):', layout=widgets.Layout(width='50%'))
next_btn = widgets.Button(description="다음 수렴 단계 진행", button_style='info', icon='forward', layout=widgets.Layout(width='180px'))
reset_btn = widgets.Button(description="중심점 리셋", button_style='warning', icon='refresh', layout=widgets.Layout(width='120px'))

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
display(widgets.HBox([k_slider, next_btn, reset_btn], layout=widgets.Layout(align_items='center', gap='10px')))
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
# [Code Example] 인공 뉴런의 기본 연산 (가중합 및 활성화 함수)
import torch

# 입력 피처(X)와 가중치(w), 편향(b) 정의
X = torch.tensor([0.5, 0.8])
w = torch.tensor([0.4, -0.2])
b = torch.tensor(-0.1)

# 가중합(Weighted Sum) 연산
weighted_sum = torch.dot(X, w) + b

# 활성화 함수(Sigmoid) 적용
output = torch.sigmoid(weighted_sum)

print(f"가중합 결과: {weighted_sum.item():.4f}")
print(f"활성화 함수 통과 후 출력값: {output.item():.4f}")
```

---

## Section 9: 단층 퍼셉트론 (Perceptron, 1957년)

> **💡 핵심 요약:** 프랑크 로젠블랫에 의해 제안된 가중치 자동 업데이트 학습 규칙 도입. 단일 결정 경계를 사용하는 이진 분류 기법으로, 선형 분리 불가능성(XOR 문제) 한계가 있었음.

* **등장 배경 및 개념:** 입력과 출력층으로만 구성된 구조에서 가중치를 오류에 따라 보정하는 학습 알고리즘(Perceptron Learning Rule)을 통합한 구체적 모델 출시.
* **이전 한계 극복 방법:** 오차가 발생했을 때 가중치를 규칙에 따라 스스로 반복 조정하여 선형 분류 경계선을 선형 학습시키는 자율 가중치 갱신 기틀 확립.
* **해당 모델의 한계점:** 선형 분리 가능한 문제만 풀 수 있어, 입력 데이터 분포가 비선형인 XOR 등 간단한 기초 논리 조합조차 판별하지 못하는 치명적인 한계 노출.

```python
# [Code Example] 단층 퍼셉트론의 논리 게이트 학습 및 XOR 한계 입증
import torch
import torch.nn as nn
import torch.optim as optim

# 1. AND 게이트 데이터 정의
X_and = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y_and = torch.tensor([[0.0], [0.0], [0.0], [1.0]])

# 2. XOR 게이트 데이터 정의
X_xor = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y_xor = torch.tensor([[0.0], [1.0], [1.0], [0.0]])

# 단층 퍼셉트론 모델 정의 (활성화 함수가 포함되지 않은 단일 선형 레이어)
class Perceptron(nn.Module):
    def __init__(self):
        super(Perceptron, self).__init__()
        self.linear = nn.Linear(2, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        return self.sigmoid(self.linear(x))

# 학습 함수
def train_perceptron(X, y):
    model = Perceptron()
    criterion = nn.BCELoss()
    optimizer = optim.SGD(model.parameters(), lr=0.1)
    for epoch in range(1000):
        optimizer.zero_grad()
        pred = model(X)
        loss = criterion(pred, y)
        loss.backward()
        optimizer.step()
    return model

# AND 게이트 학습 및 결과 확인
model_and = train_perceptron(X_and, y_and)
print("--- AND 게이트 예측 결과 ---")
with torch.no_grad():
    for x in X_and:
        print(f"입력: {x.numpy()} -> 예측: {model_and(x).item():.4f}")

# XOR 게이트 학습 및 결과 확인 (단층의 한계로 학습 불가)
model_xor = train_perceptron(X_xor, y_xor)
print("\n--- XOR 게이트 예측 결과 (학습 불가 확인) ---")
with torch.no_grad():
    for x in X_xor:
        print(f"입력: {x.numpy()} -> 예측: {model_xor(x).item():.4f}")
```

---

## Section 10: 다층 퍼셉트론 (MLP - Multi-Layer Perceptron, 1980년대)

> **💡 핵심 요약:** 단층 퍼셉트론의 선형 분리 불가능(XOR 문제) 한계를 다층 구조와 오차 역전파(Backpropagation) 알고리즘으로 해결함.

* **등장 배경 및 개념:** 단층 퍼셉트론이 XOR 논리 게이트를 해결하지 못하는 한계 극복을 위해, 은닉층(Hidden Layer)을 추가하고 비선형 활성화 함수를 도입하여 다차원 공간을 매핑함.
* **이전 한계 극복 방법:** 오차 역전파(Backpropagation) 알고리즘을 통해 출력 오차를 역방향으로 전파하여 은닉층 가중치를 자율적으로 학습함.
* **해당 모델의 한계점:** 층이 깊어질수록 기울기가 사라지는 기울기 소실(Vanishing Gradient) 현상이 발생하고, 1차원 벡터 입력 방식으로 인해 공간적·시간적 순차 데이터를 효율적으로 처리하지 못함.

```python
# [Code Example] 다층 퍼셉트론(MLP)을 활용한 XOR 문제 해결
import torch
import torch.nn as nn
import torch.optim as optim

# XOR 데이터 정의
X = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y = torch.tensor([[0.0], [1.0], [1.0], [0.0]])

# 2층 퍼셉트론 모델 정의 (은닉층 활성화 함수로 Sigmoid 사용)
class MLP(nn.Module):
    def __init__(self):
        super(MLP, self).__init__()
        self.hidden = nn.Linear(2, 4)
        self.sigmoid = nn.Sigmoid()
        self.output = nn.Linear(4, 1)

    def forward(self, x):
        x = self.hidden(x)
        x = self.sigmoid(x)
        x = self.output(x)
        x = self.sigmoid(x)
        return x

model = MLP()
criterion = nn.BCELoss()
optimizer = optim.SGD(model.parameters(), lr=0.5)

# 학습 수행
for epoch in range(1000):
    optimizer.zero_grad()
    predictions = model(X)
    loss = criterion(predictions, y)
    loss.backward()
    optimizer.step()

# 결과 확인
print("XOR 예측 결과:")
with torch.no_grad():
    for val in X:
        pred = model(val)
        print(f"입력: {val.numpy()} -> 예측: {pred.item():.4f} (실제값: {int(val[0]) ^ int(val[1])})")
```

---

## Section 11: 합성곱 신경망 (CNN - Convolutional Neural Networks, 1990년대~2010년대)

> **💡 핵심 요약:** 이미지의 공간 정보 유실 문제를 합성곱(Convolution)과 풀링(Pooling) 연산을 통한 로컬 특징 추출로 해결하여 시각 분야 혁신을 주도함.

* **등장 배경 및 개념:** MLP는 이미지를 1차원으로 직렬화하여 처리하므로 픽셀 간 공간 인접 정보가 유실됨. 이를 보완하기 위해 가중치 공유(Weight sharing)와 국소 수용야(Local receptive field) 개념을 적용한 합성곱 필터 도입.
* **이전 한계 극복 방법:** 이미지 위치 이동이나 변형에 강인한 특징 공간 표현이 가능해졌으며, 가중치 공유 덕분에 학습해야 할 매개변수의 수를 획기적으로 줄여 계산 효율을 극대화함.
* **해당 모델의 한계점:** 텍스트나 음성처럼 단어의 선후 관계 및 긴 문맥적 맥락(Sequential dependency)이 중요한 순차적 시계열 데이터 모델링에는 적합하지 않음.

```python
# [Code Example] CNN 핵심 연산(합성곱 및 풀링)의 작동 방식 시뮬레이션
import torch
import torch.nn as nn

# 가상의 1채널 5x5 이미지 데이터 정의
image = torch.tensor([[[
    [1.0, 2.0, 3.0, 0.0, 0.0],
    [0.0, 1.0, 2.0, 3.0, 0.0],
    [0.0, 0.0, 1.0, 2.0, 3.0],
    [3.0, 0.0, 0.0, 1.0, 2.0],
    [2.0, 3.0, 0.0, 0.0, 1.0]
]]])

# 3x3 크기의 합성곱 커널 및 2x2 맥스 풀링 정의
conv = nn.Conv2d(in_channels=1, out_channels=1, kernel_size=3, stride=1, padding=0, bias=False)
pool = nn.MaxPool2d(kernel_size=2, stride=2)

# 고정 가중치 주입 (경계 검출용 필터 모방)
with torch.no_grad():
    conv.weight.fill_(1.0 / 9.0) # 평균 필터

# 연산 실행
conv_output = conv(image)
pool_output = pool(conv_output)

print(f"원본 이미지 크기: {list(image.shape)}")
print(f"합성곱 통과 후 크기: {list(conv_output.shape)}")
print(f"맥스 풀링 통과 후 크기: {list(pool_output.shape)}")
print("풀링 결과 데이터:\n", pool_output.squeeze().detach().numpy())
```

---

## Section 12: 순환 신경망 및 LSTM (RNN & LSTM, 1990년대~2010년대)

> **💡 핵심 요약:** 시계열 및 텍스트 등 가변 길이 순차 데이터를 순환 연결 구조로 해결하되, 장기 의존성(Long-term dependency) 소실 한계를 게이트 구조(Cell State)의 LSTM으로 극복함.

* **등장 배경 및 개념:** 입력 차원이 고정된 기존 모델들과 달리, 이전 시점의 은닉 상태(Hidden State)를 현재 시점의 입력과 함께 재귀적으로 순환시켜 시간적 순서 정보를 인코딩함.
* **이전 한계 극복 방법:** 일반 RNN은 시퀀스가 길어질수록 기울기 소실/폭발로 앞선 정보를 잊는 '장기 의존성 문제'가 있었으나, LSTM은 셀 상태(Cell State)와 입력·망각·출력 게이트를 도입하여 장기 기억을 안정적으로 유지함.
* **해당 모델의 한계점:** 토큰을 순차적으로 하나씩 처리해야 하는 순차적 계산 연산 한계로 인해 GPU 병렬 연산의 성능을 극대화하지 못하며, 시퀀스가 매우 길어질 경우 여전히 정보 유실이 발생함.

```python
# [Code Example] LSTM 셀을 이용한 시퀀스 데이터 은닉 상태 전이 시뮬레이션
import torch
import torch.nn as nn

# 입력 차원 10, 은닉 상태 차원 20, 배치 크기 1, 시퀀스 길이 3
input_size = 10
hidden_size = 20
seq_len = 3

lstm = nn.LSTM(input_size, hidden_size, batch_first=True)

# 가상 입력 시퀀스 데이터 생성 (배치, 시퀀스 길이, 입력 차원)
inputs = torch.randn(1, seq_len, input_size)

# 초기 은닉 상태(h0) 및 셀 상태(c0) 정의
h0 = torch.zeros(1, 1, hidden_size)
c0 = torch.zeros(1, 1, hidden_size)

# LSTM 순방향 연산 실행
output, (hn, cn) = lstm(inputs)

print("LSTM 출력 텐서 크기 (배치, 시퀀스 길이, 은닉 차원):", list(output.shape))
print("최종 시점 은닉 상태 크기 (레이어 수, 배치, 은닉 차원):", list(hn.shape))
print("최종 은닉 상태 값 샘플 (앞쪽 5개 값):", hn[0, 0, :5].detach().numpy())
```

---

## Section 13: Seq2Seq와 어텐션 메커니즘 (Seq2Seq & Attention, 2014~2015년)

> **💡 핵심 요약:** 인코더-디코더의 고정 크기 컨텍스트 벡터 병목 현상을 입력 시퀀스의 모든 시점 상태를 가중 평가하는 어텐션(Attention) 메커니즘으로 해결함.

* **등장 배경 및 개념:** 번역, 요약 등 입력과 출력의 시퀀스 길이가 다른 문제를 해결하기 위해 정보를 압축하는 인코더(Encoder)와 생성하는 디코더(Decoder) 구조 도입.
* **이전 한계 극복 방법:** 인코더가 전체 입력을 하나의 고정 크기 벡터로 압축 시 앞부분 정보가 소실되는 병목을 해결함. 디코더가 매 단어 예측 시 입력의 어느 단어에 주목(Attention)할지 유사도 점수(Alignment score)를 동적으로 계산하여 적용함.
* **해당 모델의 한계점:** 기반 엔진이 여전히 순방향/역방향 순환 신경망(RNN 계열)에 종속되어 있어 시퀀스 단위 병렬 학습 불가 및 장거리 문맥 관계 포착 속도 저하 문제가 지속됨.

```python
# [Code Example] 내적 어텐션(Dot-Product Attention)의 정밀 계산 구현
import torch
import torch.nn.functional as F

# 디코더의 현재 은닉 상태 Query (1, 은닉 차원 8)
query = torch.tensor([[1.0, 0.5, -0.2, 0.1, 0.8, -0.4, 0.3, 0.2]])

# 인코더의 모든 시점 은닉 상태 Keys & Values (시퀀스 길이 3, 은닉 차원 8)
keys = torch.tensor([
    [0.8, 0.1, 0.9, -0.2, 0.4, 0.6, -0.1, 0.3],   # 입력 단어 1
    [-0.3, 0.9, 0.2, 0.5, 0.1, -0.2, 0.8, 0.9],  # 입력 단어 2
    [0.2, -0.4, 0.8, 0.9, -0.3, 0.1, 0.5, -0.2]   # 입력 단어 3
])
values = keys # 여기서는 설명을 위해 Keys와 Values를 동일하게 설정

# 1. 어텐션 스코어 계산 (Query와 각 Key 간 내적 유사도)
scores = torch.matmul(query, keys.t())

# 2. 소프트맥스를 통한 어텐션 가중치 산출
attn_weights = F.softmax(scores, dim=-1)

# 3. 어텐션 값 계산 (가중 합산 컨텍스트 벡터 도출)
context_vector = torch.matmul(attn_weights, values)

print("어텐션 가중치 (각 단어별 중요도 분포):", attn_weights.squeeze().tolist())
print("어텐션 가중치 합산 확인 (Softmax 결과 합):", attn_weights.sum().item())
print("도출된 가중 컨텍스트 벡터 크기:", list(context_vector.shape))
```

---

## Section 14: 트랜스포머 (Transformer, 2017년)

> **💡 핵심 요약:** 순환 신경망(RNN)을 전면 배제하고 자가 어텐션(Self-Attention)과 멀티헤드 어텐션 구조만을 사용하여 시퀀스 내 병렬 연산 및 장거리 문맥 학습을 완성함.

* **등장 배경 및 개념:** 기존 RNN 기반 어텐션의 연산 속도 한계를 극복하기 위해 제안됨. 입력 데이터의 순서 정보를 인코딩하는 위치 인코딩(Positional Encoding)을 도입하여 순방향 순환 과정 없이 단어 간의 전역적 관계를 계산함.
* **이전 한계 극복 방법:** 전체 시퀀스를 한 번에 처리할 수 있어 GPU 병렬 처리 효율이 비약적으로 증가함. 어텐션 경로 길이가 상수로 축소되어 시퀀스 길이에 무관하게 멀리 떨어진 단어 간의 장거리 종속성(Long-range dependency)을 왜곡 없이 유지함.
* **해당 모델의 한계점:** 시퀀스 길이가 늘어남에 따라 자가 어텐션 연산량이 시퀀스 길이의 제곱($O(N^2)$)으로 증가하여 매우 긴 문서 처리 시 메모리 요구량이 급증함.

```python
# [Code Example] PyTorch 멀티헤드 어텐션(Multi-Head Attention) 모듈 실행
import torch
import torch.nn as nn

# 임베딩 차원 16, 헤드 수 2, 배치 크기 1, 시퀀스 길이 4
embed_dim = 16
num_heads = 2
seq_len = 4

mha = nn.MultiheadAttention(embed_dim, num_heads, batch_first=True)

# 가상 텍스트 입력 시퀀스 텐서 생성
query_val = torch.randn(1, seq_len, embed_dim)
key_val = query_val
value_val = query_val

# 멀티헤드 자가 어텐션(Self-Attention) 수행
attn_output, attn_output_weights = mha(query_val, key_val, value_val)

print("어텐션 통과 후 출력 크기 (배치, 시퀀스, 임베딩 차원):", list(attn_output.shape))
print("어텐션 가중치 크기 (배치, 시퀀스, 시퀀스):", list(attn_output_weights.shape))
```

---

## Section 15: 대규모 언어 모델의 태동 (BERT & GPT, 2018~2019년)

> **💡 핵심 요약:** 트랜스포머 블록을 기반으로 무라벨 대용량 데이터 사전 학습(Pre-training) 후 다운스트림 태스크에 미세 조정(Fine-tuning)하는 이중 단계 학습 패러다임 도입.

* **등장 배경 및 개념:** 대규모 말뭉치를 활용한 자가 학습 방식을 차용함. 문맥 양방향을 예측하는 인코더 계열의 BERT와 문장 내 이전 단어로 다음 단어를 단방향 생성하는 디코더 계열의 GPT로 대별됨.
* **이전 한계 극복 방법:** 태스크마다 모델 구조를 처음부터 새로 개발해야 하던 기존 기계 학습 방식에서 탈피하여, 사전에 학습된 강력한 언어 표상 능력을 기반으로 소량의 전용 레이어와 데이터 미세 조정만으로 다양한 언어 태스크에서 최고 수준의 성능 도달 가능.
* **해당 모델의 한계점:** 모델 매개변수 크기가 기하급수적으로 확대됨에 따라 상용 기업 중심의 컴퓨팅 인프라 독점 및 막대한 학습 탄소 배출 문제 발생. 또한 정밀 튜닝이 없는 한 복잡한 복합 상식 추론 영역에서의 오류(Hallucination)가 상존함.

```python
# [Code Example] GPT(인과관계 마스킹)와 BERT(마스크 언어 모델)의 학습 메커니즘 차이 시뮬레이션
import torch

seq_len = 4

# 1. GPT 방식: 인과관계 마스킹 (Causal Mask) - 미래의 토큰을 보지 못하도록 마스킹
# 상삼각 행렬 부분을 -inf로 설정하여 Softmax 결과 가중치를 0으로 수렴하게 만듦
causal_mask = torch.triu(torch.full((seq_len, seq_len), float('-inf')), diagonal=1)

# 2. BERT 방식: 마스크 언어 모델 (Masked Language Model) - 무작위 토큰 마스킹
# 예시: 2번째 토큰([1])을 마스킹 토큰(예: 103)으로 치환하여 학습
input_tokens = torch.tensor([101, 1045, 2066, 102]) # [CLS], I, love, [SEP]
masked_input = input_tokens.clone()
masked_input[2] = 103 # 'love' -> '[MASK]'

print("--- GPT Causal Mask Matrix ---")
print(causal_mask)
print("\n--- BERT Masked Input Representation ---")
print(f"원본 문장 토큰: {input_tokens.tolist()} (I love ...)")
print(f"마스킹 문장 토큰: {masked_input.tolist()} (I [MASK] ...)")
```
