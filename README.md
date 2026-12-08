# 🏃 RunCrew Lean PRD

> **러닝을 시작한 지 얼마 안 된 20대 초보 러너**가 **혼자라서 러닝을 자꾸 빠지게 될 때**, **페이스·시간·동네가 맞는 러닝 메이트와 1:1로 매칭**되어 실제로 함께 뛴다.

AI Open Source Software · Week 18 과제 5 **"BML 기반 Lean PRD Skill 구축"** 저장소입니다. 아이디어 한 줄을 Build-Measure-Learn 기준의 린스타트업 PRD 12개 파일로 만드는 Claude Code Agent Skill(`lean-prd`)과, 그 Skill로 만든 RunCrew PRD, BML 1사이클 기록을 담고 있습니다.

[![Validate PRD](https://github.com/HC1ab/runcrew-lean-prd/actions/workflows/validate-prd.yml/badge.svg)](https://github.com/HC1ab/runcrew-lean-prd/actions/workflows/validate-prd.yml)

## 📋 채점 항목별 위치

| 파트 | 항목 | 위치 |
|---|---|---|
| **A-1** | SKILL.md (트리거, 입력 처리, BML 순서와 이유, 교차 참조, 검증, cycle 모드) | [`.claude/skills/lean-prd/SKILL.md`](.claude/skills/lean-prd/SKILL.md) (175줄) |
| **A-2** | references 보강 (변경 이력 포함) | [`references/team-and-tech-stack-guide.md`](.claude/skills/lean-prd/references/team-and-tech-stack-guide.md) 상단 변경 이력, §2.6 위치 기반 모바일 서비스 |
| **A-3** | 검증 규칙 추가 (`[targets]` 숫자 일치, `[sources]` 출처·확인일, `[assumptions]` 가정 목록) + 테스트 | [`scripts/validate_prd.py`](.claude/skills/lean-prd/scripts/validate_prd.py) 하단 `CUSTOM_RULES`, [`scripts/test_custom_rules.py`](.claude/skills/lean-prd/scripts/test_custom_rules.py) |
| A-3 | 규칙이 실제로 오류를 잡은 로그 | [`docs/validation-log/`](docs/validation-log/) |
| **A-4** | 재사용성 (다른 아이디어로 실행) | [`examples/reusability-test/`](examples/reusability-test/) |
| **B** | PRD 12개 | [`docs/prd/00-overview.md`](docs/prd/00-overview.md) ~ [`11-bml-log.md`](docs/prd/11-bml-log.md) |
| B-1 | 검증 결과 | [`docs/prd/VALIDATION.txt`](docs/prd/VALIDATION.txt) |
| B | 검토 흔적 | [`11-bml-log.md` 검토 메모](docs/prd/11-bml-log.md#검토-메모), PR [#2](https://github.com/HC1ab/runcrew-lean-prd/pull/2) (v0.1 → Skill 수정 → v0.2) |
| **C** | BML 사이클 증빙 (**가상 데이터**) | [`experiments/cycle-1/`](experiments/cycle-1/), [`11-bml-log.md` Cycle 1](docs/prd/11-bml-log.md), 실험 이슈 [#4](https://github.com/HC1ab/runcrew-lean-prd/issues/4), PR [#3](https://github.com/HC1ab/runcrew-lean-prd/pull/3) |
| **D** | 회고 | [`RETROSPECTIVE.md`](RETROSPECTIVE.md) |
| — | Skill 호출 기록 | [`docs/skill-session.md`](docs/skill-session.md) |
| 가점 | PR마다 `validate_prd.py` 자동 실행 | [`.github/workflows/validate-prd.yml`](.github/workflows/validate-prd.yml) |

> ⚠️ Part C의 Measure 데이터는 실제 사용자가 아닌 **가상 데이터**(LLM 페르소나 + 고정 시드 행동 모델)입니다. 생성 방법과 가정은 [`experiments/cycle-1/README.md`](experiments/cycle-1/README.md) §3.

## 🔑 핵심 결과

| 단계 | 결과 |
|---|---|
| PRD 생성 | Skill v1로 12개 생성 → 검토에서 지표 오류 2개 발견 (M2 분석 단위, M1 선택 편향) → **Skill 지시문 수정 후 재생성** |
| 가장 위험한 가설 | **H2** "매칭되면 두 사람 모두 나와 함께 뛴다" (불확실성 5 × 치명도 5) |
| Cycle 1 (가상) | M2 매칭 성사율 **4/9쌍 = 44.4%** (회색 지대, 표본 미달) → **재실험 (Persevere)** |
| Skill 수정 효과 | 같은 데이터를 v0.1 정의(사람 단위)로 계산하면 57.9%로 "통과" 오판 |

## 🚀 실행 방법

### Skill로 PRD 만들기

```bash
git clone https://github.com/HC1ab/runcrew-lean-prd.git
cd runcrew-lean-prd
claude
> /lean-prd          # 또는 "이런 서비스 만들려는데 PRD 만들어줘"
```

Skill은 질문을 최대 5개 한 번에 묻고, 답하지 않은 항목은 기본 가정(`[가정]`)으로 채워 `docs/prd/`에 12개 파일을 만듭니다. 실험 결과가 나오면 `/lean-prd cycle`로 BML 로그와 관련 섹션을 갱신합니다.

### 검증

```bash
python3 .claude/skills/lean-prd/scripts/validate_prd.py docs/prd
python3 -m unittest discover -s .claude/skills/lean-prd/scripts      # 추가 규칙 테스트
```

Windows에서는 `python3` 대신 `python`을 씁니다.

### Cycle 1 가상 데이터 재현

```bash
python -X utf8 experiments/cycle-1/simulate.py
```

## 📁 구조

```
.claude/skills/lean-prd/     # Skill (SKILL.md, references/, assets/prd-templates/, scripts/)
docs/prd/                    # 생성된 PRD 12개 + VALIDATION.txt
docs/skill-session.md        # Skill 호출 프롬프트·되물음·답변
docs/validation-log/         # 검증 스크립트가 오류를 잡은 기록
experiments/cycle-1/         # MVP 산출물, 가상 데이터, 시뮬레이션, 결과
examples/reusability-test/   # 다른 아이디어로 Skill 실행
RETROSPECTIVE.md             # 회고
```
