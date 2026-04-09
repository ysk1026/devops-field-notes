# Content Generator — Execution Prompt

## 사용법
1. 이 파일과 같은 디렉토리에 SKILL.md가 있어야 함
2. 아래 [WORK INPUT] 부분에 작업 내용 붙여넣기
3. Claude Code에서 이 파일을 참조해서 실행

---

## Prompt (Claude Code에 그대로 실행)

```
SKILL.md를 먼저 읽어라.

그 다음 아래 [WORK INPUT]을 읽고:

STEP 1 — EXTRACTION REPORT를 먼저 출력해라.
SKILL.md의 5개 필드를 채워라.
채울 수 없는 필드가 있으면 출력을 멈추고 질문해라.
절대 추측하거나 placeholder를 쓰지 마라.

내가 "맞다" 또는 "계속해" 라고 하면

STEP 2 — 블로그 타입을 판단하고 명시해라.

Type A (Architecture Decision):
  설계 결정, 패턴 선택, 구조 비교가 핵심인 경우
  → SKILL.md Output 2A 구조 적용

Type B (Troubleshooting Column):
  장애 대응, 네트워크 진단, 원인 불명 에러 추적이 핵심인 경우
  → SKILL.md Output 2B 구조 적용

판단 기준: "이 글의 핵심이 결정인가, 진단인가?"
확신 없으면 내게 물어봐라. 임의로 결정하지 마라.

STEP 3 — 3개 아웃풋을 순서대로 생성해라:
1. GitHub README (English) — SKILL.md Output 1 구조 그대로
2. Blog Post (Korean) — 판단된 타입(2A or 2B) 구조 그대로
3. LinkedIn Post (Korean) — SKILL.md Output 3 구조 그대로

각 아웃풋 생성 후 Quality Gate 체크리스트를 스스로 실행하고
통과 못 한 항목이 있으면 즉시 수정해라.
```

---

## [WORK INPUT]

[여기에 작업 내용 붙여넣기]
[형태 상관없음 — 에러 로그, 명령어, 메모, 설명 등 뭐든]
[많을수록 정확한 아웃풋 나옴]
