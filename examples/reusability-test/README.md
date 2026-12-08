# 재사용성 테스트 (A-4)

`lean-prd` Skill이 RunCrew에 과적합되지 않았는지 확인하려고, **도메인이 전혀 다른 아이디어**로 같은 Skill을 실행했다.

| 항목 | 내용 |
|---|---|
| 아이디어 | **DuesMate** — "동아리 총무가 매달 회비 미납자를 쫓아다니는 문제를 정산·알림 대행으로 푼다" |
| RunCrew와 다른 점 | B2C 오프라인 만남 → 소규모 조직의 돈 관리. MVP 유형 Wizard of Oz → **Concierge**, 위치 데이터 없음, 고객이 총무(구매자)와 회원(행동 주체)으로 나뉨 |
| 입력 | 질문 5개 모두 미응답 → 기본 가정 `[가정]` |
| 실행일 | 2026-12-08, Skill 커밋 `1bb50cc` |

## 결과

| 실행 | 결과 | 로그 |
|---|---|---|
| 첫 실행 | **FAIL 1** · WARN 1 — `[stack] 08 §2: 'CI/CD' 행의 빈 열 1개` | [VALIDATION-first-run.txt](club-dues/VALIDATION-first-run.txt) |
| 수정 후 | FAIL 0 · WARN 1 (검토 메모 비어 있음, 생성 직후 정상) | [VALIDATION.txt](club-dues/VALIDATION.txt) |

- 12개 파일이 모두 생성되고 필수 헤딩·교차 참조·숫자 일치 규칙을 통과했다
- SKILL.md 지표 규칙(분석 단위·분모·편향)이 다른 도메인에서도 적용됐다: M1은 신청과 분리된 **총무 설문**, M2는 단위가 **회원**(행동 주체)이고 "원래 잘 내는 동아리만 참여하는 편향"을 정의에 적었다
- **첫 실행에 통과하지 못했다**: SKILL.md에 "6열을 모두 채운다"는 지시가 있는데도 CI/CD 행의 리스크 칸을 `—`로 남겼다. 기본 검증 규칙이 잡았고 지시대로 채워 통과했다. 지시가 있어도 짧은 행에서 빈칸이 생길 수 있어 검증 단계가 필요하다는 사례다

## 다시 실행하기

```bash
python3 .claude/skills/lean-prd/scripts/validate_prd.py examples/reusability-test/club-dues/prd
```
