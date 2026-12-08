# 08. 기술 스택

| 제품 | 버전 | 최종 수정 | 관련 가설 |
|---|---|---|---|
| DuesMate | 0.1 | 2026-12-08 | 전체 |

## 1. 아키텍처 개요

```mermaid
flowchart LR
  T[총무] -->|명단·내역| F[Tally 폼]
  F --> S[(Google Sheets 정산표)]
  OP[운영자] --> S
  OP -->|미납 알림| M[회원]
```

## 2. 계층별 스택

| 계층 | 선택 | 선택 근거 (MVP 관점) | 검토한 대안 | 월 비용 (예상) | 리스크 / 전환 조건 |
|---|---|---|---|---|---|
| 프론트엔드 | Tally 폼 | 0.5일 구축 | Google Forms (파일 업로드 제약) | 0원 (출처 1) | 브랜딩 제거 필요 시 Pro |
| 백엔드 / API | 없음 → MS2 Apps Script | Concierge라 서버 불필요 | Supabase (MS0 과함) | 0원 (출처 3) | 하루 트리거 90분 초과 시 이전 |
| 데이터 | Google Sheets | 운영자가 바로 대조 | Airtable (행 제한) | 0원 (출처 2) | 동아리 20곳 초과 시 DB |
| 인증 | 없음 (총무 연락처 확인) | 로그인 없이 시작 | 카카오 로그인 (과함) | 0원 | MS3 PWA 때 도입 |
| 호스팅 / 배포 | GitHub Pages 소개 페이지 | 정적 1페이지 | Notion | 0원 (출처 4) | MS3 PWA는 Vercel |
| 분석 · 실험 | Sheets 집계 → MS2 PostHog | 이벤트가 운영자 기록 | GA4 (제품 행동 부적합) | 0원 (출처 5) | 이벤트 80만 건 시 검토 |
| CI/CD | GitHub Actions PRD 검증 | 이미 사용 | 수동 (사이클마다 누락 위험) | 0원 (공개 저장소) | MS3 PWA 추가 시 빌드·배포 job 추가 |

### 출처

1. Tally: https://tally.so/pricing — 폼·응답 무제한(공정 사용) (확인 2026-12-08)
2. Google Sheets: https://support.google.com/docs/answer/37603 — 최대 2,000만 셀 (확인 2026-12-08)
3. Apps Script: https://developers.google.com/apps-script/guides/services/quotas — 실행당 6분, 트리거 하루 90분 (확인 2026-12-08)
4. GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits — 1GB, 월 100GB (확인 2026-12-08)
5. PostHog: https://posthog.com/pricing — 이벤트 월 100만 건 무료 (확인 2026-12-08)

### ADR-1: 은행 연동 없이 Concierge로 시작

- 상황: H2는 알림 주체 변화의 효과, 1인·0원 [가정]
- 결정: 총무가 내역을 공유하고 운영자가 대조
- 결과: 2일 구축, 대신 동아리당 주 2.5시간 운영
- 되돌릴 조건: 동아리 10곳 초과

## 3. 분석 · 실험 · Feature Flag

- 이벤트 수집: Sheets 기록 — `04-requirements.md` §3 기준
- Feature Flag: MS2부터 PostHog로 알림 문구 A/B
- 코호트: 첫 사용 월 기준

## 4. 지금 하지 않을 것

| 하지 않을 것 | 다시 검토할 조건 |
|---|---|
| 은행 계좌 자동 연동 | M3 60% 이상 2사이클 + 보안 자문 후 |
| 결제 대행 | 유료 의향(M5) 확인 후 |
| 네이티브 앱 | PWA 사용 동아리 20곳 이상 |
