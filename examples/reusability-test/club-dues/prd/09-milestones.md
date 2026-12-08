# 09. 마일스톤

| 제품 | 버전 | 최종 수정 | 관련 가설 |
|---|---|---|---|
| DuesMate | 0.1 | 2026-12-08 | H1~H4 |

마일스톤은 기능 묶음이 아니라 **검증 단위**다. 기간 8주 [가정]

## 1. 마일스톤 개요

| ID | 이름 | 기간 | 검증 가설 | 핵심 산출물 | 종료 조건 | No-Go 시 |
|---|---|---|---|---|---|---|
| MS0 | 납부 행동 검증 | W1~W2 | H2, H1 | Concierge 정산·알림, 총무 설문 | M2 ≥ 80%, M1 ≥ 70% | P1 |
| MS1 | 재사용 검증 | W3~W4 | H3 | 결과 보고·재신청 | M3 ≥ 60% | P2 |
| MS2 | 자동화 유지 검증 | W5~W6 | H2 | Apps Script 자동 알림 | M2 ≥ 80% | P1 |
| MS3 | 추천 성장 검증 | W7~W8 | H4 | 추천 링크 | M4 ≥ 30% | P3 |

## 2. 마일스톤 상세

### MS0 — 납부 행동 검증 (W1~W2)
- 검증 가설: H2, H1
- MVP 유형: Concierge
- 산출물: 정산표, 알림 템플릿, 총무 설문
- 종료 조건: M2 ≥ 80% (동아리 3곳), M1 ≥ 70% (설문 20명)
- Go: MS1
- No-Go: M2 < 60% → P1. 회색 지대 → 알림 시점 변경
- 담당: PM·운영

### MS1 — 재사용 검증 (W3~W4)
- 검증 가설: H3
- MVP 유형: Concierge
- 산출물: 결과 보고, 재신청 링크
- 종료 조건: M3 ≥ 60%
- Go: MS2
- No-Go: M3 < 40% → P2
- 담당: PM·운영

### MS2 — 자동화 유지 검증 (W5~W6)
- 검증 가설: H2 (자동 알림으로도 유지되는가)
- MVP 유형: Piecemeal (Apps Script)
- 산출물: 자동 알림 스크립트
- 종료 조건: M2 ≥ 80%
- Go: MS3
- No-Go: M2 < 60% → P1
- 담당: 자동화

### MS3 — 추천 성장 검증 (W7~W8)
- 검증 가설: H4
- MVP 유형: Single-feature (추천 링크)
- 산출물: 추천 링크
- 종료 조건: M4 ≥ 30%
- Go: 유료화 검토
- No-Go: M4 < 15% → P3
- 담당: PM

## 3. GitHub 매핑

| PRD 요소 | GitHub |
|---|---|
| MS0~MS3 | Milestones |
| H# | Issue · `hypothesis` |
| E# | Issue · `experiment` |

## 4. 일정

```mermaid
gantt
  title DuesMate 마일스톤
  dateFormat YYYY-MM-DD
  section MS0
  납부 행동 :m0, 2027-03-02, 14d
  section MS1
  재사용 :m1, after m0, 14d
  section MS2
  자동화 :m2, after m1, 14d
  section MS3
  추천 :m3, after m2, 14d
```
