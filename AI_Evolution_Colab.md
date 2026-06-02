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

## Section 2: 기호주의 AI와 지식 기반 시스템 (1970~1980년대)

> **💡 핵심 요약:** 인간 전문가의 지식을 컴퓨터가 이해할 수 있는 기호와 규칙으로 부호화하여 문제를 해결하는 방식. 의료 진단 등 특정 도메인에서 성과를 냈으나, 상식 부재 및 수동 코딩의 한계가 있었음.

* **2.1 지식 및 논리 기반 접근법 (Symbolic AI):** 인간 전문가의 지식, 규칙, 사실, 관계 등을 논리 기호나 온톨로지로 인코딩하여 시스템에 입력함.
* **2.2 연역적 추론 엔진과 전문가 시스템:** 사전에 구축된 지식망 상에서 검색, 매칭, 연역적 논리 추론을 수행하여 결론을 도출함 (예: 의료 진단 프로그램 MYCIN).
* **2.3 CS적 한계와 지식 공학의 병목:** 세상에 대한 기초적인 상식(Common sense) 결여 및 개발자가 수많은 규칙을 수동으로 입력해야 하는 지식 구축의 한계가 있었음.

```python
# [Code Example] 전문가 시스템 기반 의료 진단 (MYCIN 모방)
def expert_system_diagnosis(symptoms):
    # 명시적으로 정의된 지식(규칙) 기반 추론
    if "기침" in symptoms and "발열" in symptoms:
        return "진단: 감기 또는 독감일 확률이 높습니다."
    elif "복통" in symptoms:
        return "진단: 소화기 질환이 의심됩니다."
    else:
        return "진단: 입력된 증상에 대한 규칙이 지식베이스에 없습니다."

patient_symptoms = ["기침", "발열"]
print(expert_system_diagnosis(patient_symptoms))
```

---

## Section 3: 예측의 진화: 시간의 흐름에 따른 이론과 한계

> **💡 핵심 요약:** 데이터 처리 및 예측 모델링의 발전 과정을 3단계로 분류. 초기 데이터 처리에서 휴리스틱 탐색, 단순 통계적 예측으로의 고도화 흐름을 분석함.

* **1. 초기 단계 (기초 데이터 처리 및 서술적 분석):** 명시적 규칙에 따른 데이터 정렬, 필터링, 평균 계산 수행. 기계 자율 학습 기능은 부재함.
* **2. 발전 단계 (고전적 휴리스틱과 탐색 이론):** 인간의 경험 법칙과 시행착오 전략을 알고리즘화하여 근사치를 도출함 (예: 미니맥스 알고리즘). 단, 범용성이 부족했음.
* **3. 과도기 단계 (단순 통계적 예측 및 최적화):** 선형 및 로지스틱 회귀 등 통계적 모델 도입을 통해 과거 데이터 기반의 예측 수행. 단순 통계 규칙 의존으로 인해 기계의 자율적 적응 능력은 미흡함.

```python
# [Code Example] 통계적 회귀를 이용한 단순 예측
import numpy as np
from sklearn.linear_model import LinearRegression

# 과거 데이터 (예: 공부 시간 대비 점수)
X = np.array([[1], [2], [3], [4]]) # 공부 시간
y = np.array([20, 40, 60, 80])     # 점수

model = LinearRegression()
model.fit(X, y) # 데이터의 선형 패턴 학습

# 미래 데이터 예측 (5시간 공부했을 때)
future_X = np.array([[5]])
prediction = model.predict(future_X)
print(f"5시간 공부 시 예상 점수: {prediction[0]}점")
```

---

## Section 4: 고전적 휴리스틱 및 탐색 알고리즘 (Classical Heuristics)

> **💡 핵심 요약:** 문제 해결 성능 향상을 위한 탐색 탐구를 지원했으나, 개발자가 사전에 설정한 규칙 범위 밖의 새로운 환경에서는 적응 한계를 보임.

* **등장 배경 및 개념:** 복잡한 연산 해결을 위해 인간의 경험 법칙, 패턴 인식, 시행착오 전략을 알고리즘에 반영하여 근사치를 산출함.
* **이전 한계 극복 방법:** 정적 필터링·정렬 수준의 데이터 처리 한계를 극복하고 컴퓨터가 복잡한 탐색 문제를 스스로 수행하도록 유도함.
* **해당 모델의 한계점:** 프로그래머가 명시한 로직을 이탈할 수 없어 동적 환경에서의 적응력과 일반화 성능이 부족했음.

```python
# [Code Example] 휴리스틱 기반 탐색 알고리즘 컨셉 (미니맥스)
def minimax_heuristic_concept(game_state):
    # 실제 게임 트리를 탐색하는 대신, 현재 상태를 평가하는 휴리스틱 함수
    if game_state == "winning_position":
        return 100
    elif game_state == "losing_position":
        return -100
    else:
        # 인간의 경험법칙을 적용한 대략적인 점수 산출
        return 10

state = "neutral_position"
score = minimax_heuristic_concept(state)
print(f"현재 게임 상태에 대한 휴리스틱 평가 점수: {score}")
```

---

## Section 5: 논리 및 지식 기반 전문가 시스템 (Expert Systems)

> **💡 핵심 요약:** 특정 전문 도메인 내에서 뛰어난 해결 능력을 증명했으나, 기계에 인간 수준의 보편적 상식을 완전히 주입하는 데 실패하고 구현 병목을 겪음.

* **등장 배경 및 개념:** 인간 전문가가 지닌 도메인 지식을 기호화하여 저장하고 연역적 추론 과정을 통해 결론을 도출함.
* **이전 한계 극복 방법:** 단순 근사치 산출을 넘어 의료, 공학 등 전문 분야에서 실제 전문가와 유사한 진단 및 의사결정을 수행함.
* **해당 모델의 한계점 (지식 공학의 병목과 상식 부재):** 현실 세계의 모든 논리와 지식을 수동 규칙으로 입력하는 데 한계가 존재했으며, 기초적 상식(Common sense) 결여로 예외 상황에서 시스템 오작동 발생함.

```python
# [Code Example] 지식베이스와 온톨로지 기반의 논리 탐색
knowledge_base = {
    "새": ["날개", "깃털", "비행가능"],
    "펭귄": ["새", "수영가능", "비행불가능"] # 예외 상식 처리의 어려움
}

def query_knowledge(subject, trait):
    if subject in knowledge_base and trait in knowledge_base[subject]:
        return True
    return False

# 예외 처리를 명시적으로 해주지 않으면 논리적 모순이 발생하기 쉬움
print(f"펭귄은 비행이 가능한가?: {query_knowledge('펭귄', '비행가능')}")
```

---

## Section 6: 전통적 기계 학습 (Traditional Machine Learning)

> **💡 핵심 요약:** 명시적 지식 입력 방식에서 탈피하여 데이터의 통계적 학습(지도/비지도)을 유도하는 패러다임 도입. 다양한 수학적·통계적 기법을 기반으로 선형 분류, 의사결정 나무, 서포트 벡터 머신(SVM), K-평균 군집화 등의 모델이 발전했으나, 사람이 직접 유의미한 특징을 정의해야 하는 한계가 존재함.

* **6.1 선형 및 로지스틱 회귀 (Linear & Logistic Regression)**
  * **개념 및 등장 배경:** 입력 피처들의 선형 결합을 사용하여 종속 변수를 예측하는 기법으로, 연속적인 수치를 예측하는 선형 회귀와 분류 확률을 예측하는 로지스틱 회귀가 대표적임.
  * **이전 한계 극복 방법:** 데이터를 수치적 관계식으로 정량화하여 복잡한 규칙 처리 장치 없이도 고차원 입력 데이터에 대해 연속성 있는 추론과 빠른 학습/예측을 가능하게 함.
  * **해당 모델의 한계점:** 관계가 비선형적이거나 변수 간 상호작용이 복잡할 때 예측 성능이 크게 저하되며, 데이터 분포가 왜곡되거나 이상치(Outlier)에 민감하게 반응함.
* **6.2 의사결정 나무 및 랜덤 포레스트 (Decision Tree & Random Forest)**
  * **개념 및 등장 배경:** 특정 기준에 따라 데이터 영역을 순차적으로 분할해 나가는 스무고개 형태의 결정 트리(Decision Tree)와, 다수의 나무 모델을 결합하는 앙상블 기법(Random Forest).
  * **이전 한계 극복 방법:** 데이터 전처리가 용이하고 비선형 관계를 유연하게 표현할 수 있으며, 다수의 모델을 결합하여 단일 의사결정 나무의 과적합(Overfitting) 문제를 획기적으로 방지함.
  * **해당 모델의 한계점:** 트리의 깊이가 깊어질수록 리소스 소모가 크며, 여전히 이미지, 텍스트와 같이 그리드 또는 시퀀스로 이루어진 고밀도 다차원 데이터를 효율적으로 부호화하기 어려움.
* **6.3 서포트 벡터 머신 (Support Vector Machine, SVM)**
  * **개념 및 등장 배경:** 클래스 간의 경계선(초평면)과 가장 가까운 데이터 포인트(Support Vector) 사이의 거리(Margin)를 최대화하여 결정 경계를 긋는 강력한 지도학습 모델.
  * **이전 한계 극복 방법:** 커널 트릭(Kernel Trick)을 적용해 저차원 데이터를 고차원 특징 공간으로 사상함으로써, 복잡하고 분할하기 까다로운 비선형 패턴도 정밀하게 분류함.
  * **해당 모델의 한계점:** 대용량 데이터셋에서 학습 연산 속도가 매우 느리며, 노이즈가 많거나 데이터가 겹치는 영역이 클 때 커널과 초매개변수(Hyperparameter) 튜닝의 난이도가 높음.
* **6.4 K-평균 군집화 (K-Means Clustering)**
  * **개념 및 등장 배경:** 사전 정의된 군집 수(K)에 맞추어 레이블이 지정되지 않은 데이터 포인트들을 유사한 그룹으로 자율 분류하는 대표적인 비지도 학습 알고리즘.
  * **이전 한계 극복 방법:** 정답 데이터(Label) 구축 비용이 많이 드는 환경에서도, 데이터 간의 수학적 거리만을 기반으로 자율적으로 유사 그룹군(Cluster)을 도출함.
  * **해당 모델의 한계점:** 사전에 군집 개수 K를 수동으로 설정해야 하고 초기 중심점 위치에 매우 민감하며, 원형이나 타원형이 아닌 복잡한 기하학적 형태의 군집 분리에는 한계가 존재함.

```python
# [Code Example] 전통적 머신러닝의 대표적인 모델 비교 분석 (scikit-learn 사용)
import numpy as np
from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.cluster import KMeans

# 1. 시뮬레이션용 데이터셋 생성 (비선형 분포인 두 초승달 모양 데이터)
X, y = make_moons(n_samples=100, noise=0.15, random_state=42)

# 2. 각 전통적 머신러닝 모델의 초기화 및 학습
# (1) 로지스틱 회귀 (선형 경계 분류)
lr_clf = LogisticRegression()
lr_clf.fit(X, y)

# (2) 의사결정 나무 (비선형 분할 규칙 학습)
dt_clf = DecisionTreeClassifier(max_depth=3, random_state=42)
dt_clf.fit(X, y)

# (3) 서포트 벡터 머신 (RBF 비선형 커널 기반 분류)
svm_clf = SVC(kernel='rbf', C=1.0, random_state=42)
svm_clf.fit(X, y)

# (4) K-평균 군집화 (비지도 학습 - 라벨 정보 y 없이 학습 진행)
kmeans = KMeans(n_clusters=2, random_state=42, n_init='auto')
kmeans.fit(X)

# 3. 새로운 데이터 샘플 [[0.5, 0.0]]에 대한 예측 수행 및 결과 출력
test_data = np.array([[0.5, 0.0]])

lr_pred = lr_clf.predict(test_data)
dt_pred = dt_clf.predict(test_data)
svm_pred = svm_clf.predict(test_data)
kmeans_pred = kmeans.predict(test_data)

print("=== [[0.5, 0.0]] 가상 데이터 예측 비교 ===")
print(f"1) 로지스틱 회귀 예측 클래스: {lr_pred[0]}")
print(f"2) 의사결정 나무 예측 클래스: {dt_pred[0]}")
print(f"3) 서포트 벡터 머신 예측 클래스: {svm_pred[0]}")
print(f"4) K-Means 군집화 군집 인덱스: {kmeans_pred[0]} (라벨 없는 상태 분류)")
```


---

## Section 7: 인공 신경망 (Artificial Neural Network)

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

## Section 8: 단층 퍼셉트론 (Perceptron, 1957년)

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

## Section 9: 다층 퍼셉트론 (MLP - Multi-Layer Perceptron, 1980년대)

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

## Section 10: 합성곱 신경망 (CNN - Convolutional Neural Networks, 1990년대~2010년대)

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

## Section 11: 순환 신경망 및 LSTM (RNN & LSTM, 1990년대~2010년대)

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

## Section 12: Seq2Seq와 어텐션 메커니즘 (Seq2Seq & Attention, 2014~2015년)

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

## Section 13: 트랜스포머 (Transformer, 2017년)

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

## Section 14: 대규모 언어 모델의 태동 (BERT & GPT, 2018~2019년)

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
