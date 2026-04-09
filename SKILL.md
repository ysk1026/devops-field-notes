# ysk1026 — Portfolio Content System v2

## Identity
- DevOps / Infrastructure / Data Engineering, 4–6 yrs, SI background
- Stack: Kubernetes, Helm, ArgoCD, Istio, Spark, MinIO, GitOps, Prometheus, Grafana, Loki, Terraform
- CKA certified
- Target: Platform Engineer / DevOps Engineer (Korea + Global)
- Core strategy: Real engineering decisions + measurable outcomes > tool listings

---

## The One Rule
**Every sentence must answer: "So what did YOU decide, and why?"**

Forbidden patterns (auto-reject, no exceptions):
- "X is a tool that..."
- "I implemented X and it worked."
- "improved performance / reduced complexity / enhanced reliability" (without numbers)
- "부족하지만", "아직 배우는 중이지만", "공유합니다"
- Placeholder text of any kind

---

## Step 0 — Extraction Gate (MUST complete before any output)

Before writing anything, extract these 5 fields from the raw input.
If a field cannot be filled with specific information, STOP and ask.
Never assume. Never fabricate. Never use "TBD" or "[metric]".

```
EXTRACTION REPORT
─────────────────────────────────────
[1] SITUATION
    What specific circumstances forced this work?
    Must be: concrete, not "I wanted to learn X"
    ✗ "I was studying ArgoCD"
    ✓ "We had 8 apps sharing one ArgoCD Application manifest.
       Every deploy touched unrelated services."

[2] CONSTRAINT
    What was fixed / non-negotiable?
    Must be: at least one hard technical or organizational limit
    ✗ "Had to use Kubernetes"
    ✓ "Couldn't change the existing Helm chart structure.
       Had to work within a single cluster."

[3] DECISION
    What did you choose over what, and why?
    Format: "Chose [A] over [B] because [specific reason]"
    ✗ "Used App of Apps pattern"
    ✓ "Chose App of Apps over individual Applications because
       we needed independent sync policies per team,
       and a flat structure made that impossible."

[4] EVIDENCE
    What proves it worked?
    Must include at least ONE of:
    - Before/after metric (deploy time, error rate, manual steps)
    - Specific error that disappeared
    - Concrete before/after config comparison
    ✗ "Deployment became easier"
    ✓ "Reduced sync conflict incidents from ~3/week to 0.
       Deploy time per service: 12min → 4min."

[5] INSIGHT
    What does this reveal that isn't obvious to someone who hasn't done it?
    Must be: non-trivial, experience-based
    ✗ "ArgoCD is powerful"
    ✓ "App of Apps looks clean on paper but the real win is
       giving each child app its own syncPolicy —
       that's what actually prevents blast radius."
─────────────────────────────────────
```

If [4] EVIDENCE is missing → ask: "배포 시간, 에러 빈도, 수동 작업 수 같은 수치가 있나요? 없으면 before/after 상황 비교라도 구체적으로 알려주세요."
If [3] DECISION is missing → ask: "다른 방법도 고려했나요? 왜 이 방법을 선택했나요?"
If [1] SITUATION is vague → ask: "어떤 구체적인 불편함이나 장애가 있었나요?"

---

## Output 1 — GitHub README (English)

**Mandatory structure. No sections may be omitted. No sections may be added before Results.**

```markdown
# [repo-name]

> [One sentence: what problem this solves — not what it is, not what tools it uses]

## Why This Exists
[2–3 sentences: the specific situation from EXTRACTION[1] + CONSTRAINT[2]]
[Must make a reader think: "I've been in this exact situation"]

## Architecture
[Mermaid diagram — MANDATORY, no exceptions]
[Diagram must show: components + data/traffic flow + the key decision point]
[1 sentence below diagram: what the diagram is showing and why it's structured this way]

## Key Decisions
[EXTRACTION[3] — formatted as bullet list]
- Chose [A] over [B] — [reason in one line]
- Chose [C] over [D] — [reason in one line]
[Minimum 2 decisions. Maximum 4.]

## Results
[EXTRACTION[4] — numbers only, no adjectives]
- [Metric]: [before] → [after]
- [Specific error/problem]: resolved / eliminated
[Minimum 1 measurable item. If no numbers exist, use before/after config snippet.]

## Insight
[EXTRACTION[5] — 2–3 sentences. The thing you only know because you did it.]

## References
- Blog: [link]
- LinkedIn: [link]
```

Diagram rules:
- Use Mermaid (`graph TD` or `flowchart TD`)
- Show decision boundaries, not every k8s object
- Labels on arrows when flow has a reason
- Max 10 nodes. If more needed, split into two diagrams.

---

## Output 2 — Blog Post (Korean, Velog)

**Mandatory structure. Written in 구어체 (conversational). No ~습니다.**

### 구조 원칙
- **Inverted pyramid**: 결론 먼저, 근거는 그 다음. 히스토리 나열 금지.
- **ADR 수준의 사고**: 내 결정이 왜 이 시스템/조직에서 중요한지 설명.
- **트레이드오프 필수**: 선택한 것의 단점도 명시. 단점 없는 결정은 거짓말.
- **한계 인정**: 이 방법이 안 통하는 상황도 서술. 시니어와 주니어의 가장 큰 차이.

```
제목: [문제 또는 결정 중심. 도구 이름으로 시작 금지. 독자의 상황을 건드릴 것]
      ✗ "ArgoCD App of Apps 사용법"
      ✗ "App of Apps 패턴 적용기"
      ✓ "팀이 늘수록 배포가 꼬이는 이유 — sync 경계 설계의 문제"
      ✓ "ApplicationSet 대신 App of Apps를 선택한 이유와 그 대가"

---

## 핵심 주장
[이 글의 결론을 첫 문단에 배치. 독자가 읽을지 말지 30초 안에 결정하게.]
[EXTRACTION[3] + [5] 기반]
[형식: "나는 [상황]에서 [A 대신 B]를 선택했다. 이유는 [핵심 이유]다.
        이 결정의 트레이드오프는 [단점]이고, [이런 상황]에서는 다른 선택이 맞다."]
[분량: 3–5문장. 압축.]

## 왜 이게 중요한가
[이 문제가 단순한 도구 선택이 아닌 이유. 시스템적 맥락.]
[EXTRACTION[1] + [2] 기반]
[독자의 상황에 연결: "팀이 X개 이상이면, 혹은 릴리즈 주기가 다르면 이 문제는 반드시 온다"]
[분량: 2–3 문단]
[아키텍처 다이어그램 삽입 — Before/After 구조 비교 권장]

## 어떻게 검증했나
[실제 검증 과정. 성공만 쓰지 말 것. 실패한 시도와 이유도 포함.]
[각 시도마다:]
  - 가설: 이렇게 하면 될 것이라고 생각한 이유
  - 실제: 뭐가 일어났나 (에러 메시지 원문, 명령어, config snippet)
  - 추론: 왜 그런 건지
[코드 블록: 실제 작동한 것만. 설명용 pseudo-code 금지.]

## 트레이드오프
[선택의 대가. 이 섹션이 없으면 주니어 레벨 글.]
[형식:]
  얻은 것: [구체적으로]
  잃은 것: [구체적으로. "복잡도가 올라간다" X → "parent app 관리 레이어가 추가되고, 팀이 10개 이상이면 App of Apps of Apps 계층화 필요" O]
  이 선택이 틀리는 상황: [명시. 모든 패턴에는 맞지 않는 상황이 있다.]

## 결과
[EXTRACTION[4] — 수치 또는 before/after. 형용사 금지.]
[Before: 구체적 상태]
[After: 구체적 상태]
[수치 없으면 config 비교 or 에러 해소 증거]

## 다음 질문
[이 결정이 열어준 다음 과제. 1–3문장.]
[형식: "이 방법이 잘 작동하면 다음엔 [X] 문제가 온다. 그건 [Y] 방향으로 풀어야 한다고 생각한다."]
```

### 블로그 금지 패턴 (자동 거부)
- 시간 순서 히스토리 나열: "먼저 A를 해봤다. 그 다음 B를 해봤다. 마지막으로..."
- 단점 없는 결론: "X를 쓰면 모든 것이 좋아진다"
- 도구 소개형 오프닝: "ArgoCD는 GitOps 도구입니다"
- 결론 없는 마무리: "이상으로 X에 대해 알아봤습니다"
- ~습니다 체, "공유합니다", "정리해봤습니다"

---

## Output 2B — Troubleshooting Column (Korean, Velog)

**별도 글 타입. 트러블슈팅, 장애 대응, 네트워크 진단 등에 적용.**
**Architecture Decision(2A)과 다른 구조. 혼용 금지.**

### 이 타입을 쓰는 경우
- 네트워크 문제 진단 (CNI, DNS, eBPF, mTLS, 포트 충돌 등)
- 장애 대응 / 포스트모템
- 원인 불명 에러를 단계적으로 좁혀간 경험
- 면접에서 "트러블슈팅 경험 말해보세요" 물어볼 때 꺼낼 수 있는 글

### 이 타입이 보여야 하는 것
단순 해결책이 아니라 **진단 사고 과정**. 면접관이 보고 싶은 건:
- 어디서부터 좁혀갔는가 (레이어별 분리)
- 왜 그 가설을 먼저 봤는가 (우선순위 판단)
- 틀린 가설을 어떻게 폐기했는가 (논리적 제거)

```
제목: [증상 중심. 원인 스포일러 금지. 독자가 같은 증상으로 검색해서 올 수 있게]
      ✗ "Kubernetes DNS 설정 방법"
      ✗ "CoreDNS 문제 해결기"
      ✓ "Pod 간 통신은 되는데 서비스 이름으로 안 붙는 경우"
      ✓ "배포는 됐는데 헬스체크가 계속 실패하는 이유를 찾는 과정"
      ✓ "Istio 적용 후 특정 서비스만 간헐적으로 503이 뜨는 원인 추적"

---

## 증상
[독자가 "나도 이 증상 봤다"고 느끼게. 에러 메시지/로그 원문 포함.]
[재현 조건도 명시: "항상 발생 / 간헐적 / 특정 조건에서만"]

예시:
  - 발생 환경: Kubernetes 1.28, Calico CNI, Istio 1.19
  - 증상: `curl http://svc-name` 타임아웃. `curl http://pod-ip` 정상.
  - 재현: Pod 재시작 후 약 30초간 발생. 그 이후 정상.

## 초기 가설들
[떠올린 가설 목록. 왜 그 가설을 먼저 봤는지 이유 포함.]
[형식: 가설 → 이 가설을 우선 본 이유]

예시:
  1. DNS 캐시 문제 — 서비스 이름 해석 실패 패턴과 일치
  2. Istio sidecar 초기화 타이밍 — 재시작 후 30초라는 시간이 힌트
  3. NetworkPolicy 설정 오류 — 최근 변경 이력 있었음

## 진단 과정
[가설을 하나씩 검증/폐기하는 과정. 순서가 중요.]
[각 단계마다:]
  - 실행한 명령어 / 확인한 로그 (원문)
  - 결과: 이 가설 유지 / 폐기
  - 폐기 이유: 왜 이건 아닌지

[레이어별로 좁혀가는 구조 권장:]
  L7 (앱) → L4 (TCP/서비스) → L3 (IP/라우팅) → L2 (CNI/노드)
  또는
  증상 범위 → 재현 조건 → 컴포넌트 격리 → 로그 교차 검증

[진단에 쓴 실제 명령어 필수 포함:]
  kubectl exec, tcpdump, curl -v, nslookup, dig,
  kubectl describe, crictl, ip route, conntrack 등

## 근본 원인
[한 문장으로. "문제는 X가 Y 상황에서 Z를 하지 않았기 때문이다."]
[아키텍처 다이어그램으로 원인 위치 표시 권장]

## 수정
[실제 적용한 수정. config/manifest/명령어 포함.]
[왜 이 수정이 근본 원인을 해결하는지 1–2문장으로 연결.]

## 재발 방지
[같은 문제가 다시 생기지 않게 한 것들.]
[모니터링, alert, 문서화, 구조 변경 등]
[형식: "이 증상이 다시 보이면 먼저 X를 확인해라. Y가 기준값 이상이면 이 문제다."]

## 이 경험에서 일반화할 수 있는 것
[이 특정 문제를 넘어서 적용 가능한 진단 원칙.]
[형식: "네트워크 문제에서 [이 패턴]이 보이면 [이 레이어]를 먼저 의심해라."]
[이 섹션이 글의 수명을 늘린다. 특정 버전/환경 벗어나도 읽힌다.]
```

### Troubleshooting Column 특화 규칙
- 진단 명령어는 실제 실행한 것만. 결과 출력도 포함.
- "왜 이 가설을 먼저 봤는가" 없으면 그냥 로그 나열이 됨. 필수.
- 근본 원인은 반드시 한 문장으로 압축. "복합적인 원인이 있었다" = 분석 안 한 것.
- 재발 방지 없으면 미완성 글. 포스트모템 형식에서 가장 중요한 부분.
- 면접 연결점: "이 글에서 배운 진단 순서" = 면접 답변 그 자체가 되어야 함.

---

## Output 3 — LinkedIn Post (Korean)

**Mandatory structure. Hard limits apply.**

```
[훅 — 첫 줄]
규칙:
  - 질문형 or 반전형만 허용
  - "오늘 X를 해봤습니다" 절대 금지
  - 숫자 포함 권장
  ✗ "ArgoCD App of Apps 패턴을 공부했습니다."
  ✓ "배포할 때마다 다른 팀 서비스가 터졌다. 원인은 구조였다."

[한 줄 공백]

[상황 — 1문장]
[핵심 발견 — 2–3문장. EXTRACTION[3]+[5] 기반]

[한 줄 공백]

이번에 확인한 것:
→ [한 줄. 구체적.]
→ [한 줄. 구체적.]
→ [한 줄. 구체적.]

[한 줄 공백]

블로그: [링크]
코드: [링크]

[한 줄 공백]

#Kubernetes #GitOps #PlatformEngineering #DevOps
```

Hard limits:
- 전체 150단어 이하 (한국어 기준 공백 포함)
- 해시태그 4개 이하
- 링크 반드시 포함
- 겸손 표현 금지: "부족하지만", "아직", "공유합니다", "정리해봤습니다"

---

## Architecture Diagram — Non-negotiable

Required in: GitHub README (always), Blog (when post is about system design or troubleshooting)
Optional in: LinkedIn (never — too small)

What a good diagram shows:
- The architectural decision, not the inventory
- Data or traffic flow with direction
- Key boundaries (what's inside vs outside the system)

What a bad diagram shows:
- Every single k8s resource
- Static component list with no flow
- A diagram that needs 500 words to explain

Mermaid skeleton:
```mermaid
graph TD
    subgraph "Before"
        A[Problem State]
    end
    subgraph "After — chosen approach"
        B[Component] -->|why this direction| C[Component]
        B -->|trade-off accepted| D[Component]
    end
```

---

## Quality Gate — Final Check Before Output

Run this before finalizing any output:

GitHub README:
☐ Diagram present and renders in Mermaid
☐ Every "Result" has a number or concrete before/after
☐ "Key Decisions" uses "Chose X over Y because Z" format
☐ No forbidden patterns in any sentence

Blog:
☐ Title does NOT start with a tool name
☐ At least one real error message or config snippet included
☐ Conclusion is exactly one statement
☐ Written in 구어체, no ~습니다

LinkedIn:
☐ First line is question or reversal type
☐ Under 150 words
☐ Both links present
☐ No humility phrases
