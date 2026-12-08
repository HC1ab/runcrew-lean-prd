# 08. 기술 스택

| 제품 | 버전 | 최종 수정 | 관련 가설 |
|---|---|---|---|
| RunCrew | 0.2 | 2026-12-08 | 전체 |

선택 원칙: ① 2주 내 첫 사용자 도달 ② 분석 이벤트 심기 쉬움 ③ Feature Flag 가능 ④ 팀이 이미 아는 것 ⑤ 무료/종량제 시작

## 1. 아키텍처 개요

MS0~MS1은 코드 없는 Wizard of Oz 구성이고, MS2에서 Apps Script로 자동화, MS3에서 PWA를 붙인다.

```mermaid
flowchart LR
  U[신청자 모바일] -->|신청·체크인| T[Tally 폼]
  T -->|응답 연동| S[(Google Sheets<br/>매칭 시트)]
  OP[운영자] -->|수동 매칭 MS0~MS1| S
  OP -->|안내·리마인드| U
  S -. MS2 .-> AS[Apps Script<br/>자동 매칭·리마인드]
  U -. MS3 .-> PWA[PWA 매칭 화면]
  PWA -. 이벤트·Feature Flag .-> PH[PostHog]
  GH[GitHub Actions] -->|PRD 검증| R[(이 저장소)]
```

## 2. 계층별 스택

| 계층 | 선택 | 선택 근거 (MVP 관점) | 검토한 대안 | 월 비용 (예상) | 리스크 / 전환 조건 |
|---|---|---|---|---|---|
| 프론트엔드 | Tally 폼 (문제 설문·신청·체크인) | ① 0.5일 구축, 모바일 대응 기본 제공 ② 응답 = 이벤트 | Google Forms (숨은 필드·응답 미리 채우기 제약), Flutter 앱 (스토어 심사로 사이클 1~2주 지연), PWA (MS0에는 과함) | 0원 (Tally 폼·응답 무제한, 공정 사용 범위 — 출처 1) | 브랜딩 제거·커스텀 도메인이 필요해지면 Pro $24/월 (출처 1). MS3에서 PWA로 전환 |
| 백엔드 / API | 없음 → MS2 Google Apps Script | ④ MS0~MS1은 운영자가 직접 매칭하므로 서버 불필요. MS2에 Sheets 위에서 바로 자동화 | Supabase Edge Functions (설정 비용, MS0에 불필요), Firebase Functions (결제 수단 등록 필요) | 0원 (개인 계정 실행당 6분, 트리거 합계 하루 90분 — 출처 4) | 하루 트리거 실행 90분 초과 또는 신청 주 100건 초과 시 Supabase로 이전 |
| 데이터 | Google Sheets (신청·매칭·체크인 시트) | ① Tally 응답이 바로 쌓이고 운영자가 필터로 매칭 ④ 이미 사용 중 | Supabase Postgres (PostGIS 반경 검색은 MS3 이후 필요), Airtable (무료 행 수 제한) | 0원 (스프레드시트당 최대 2,000만 셀 — 출처 3) | 개인정보 접근자가 2명 이상이 되거나 행 1만 개 초과 시 DB로 이전 |
| 인증 | 없음 (휴대폰 번호 확인 + 운영자 수동 확인) | ① 로그인 없이 신청해야 전환율이 떨어지지 않음. 본인 확인은 운영자가 안내 메시지로 대체 | Firebase Auth 전화 인증 (MS0에 과함), 학교 메일 인증 (P2 Pivot 시 도입) | 0원 | 노쇼·허위 신청이 매칭의 10% 이상이면 학교 메일 인증 도입 (P2) |
| 호스팅 / 배포 | GitHub Pages (서비스 소개·안전 수칙 페이지) | ① 정적 페이지 1개, 저장소와 함께 배포 ⑤ 무료 | Notion 공개 페이지 (커스텀 도메인 제약), Vercel (MS3 PWA 때 검토) | 0원 (사이트 1GB, 월 100GB 소프트 한도 — 출처 5) | MS3 PWA는 Vercel 또는 Firebase Hosting으로 이전 |
| 분석 · 실험 | Google Sheets 집계 → MS2부터 PostHog | ② MS0~MS1 이벤트는 폼 제출·운영자 기록이라 시트로 충분 ③ MS2 이후 PostHog로 Feature Flag 실험 | GA4 (제품 내 행동 분석에 부적합), Amplitude (Feature Flag 별도) | 0원 (PostHog 이벤트 월 100만 건, Feature Flag 요청 월 100만 건 무료, 카드 불필요 — 출처 2) | 월 이벤트 80만 건 도달 시 샘플링 또는 유료 전환 검토 |
| CI/CD | GitHub Actions (`validate-prd.yml`) | PRD 변경 PR마다 형식·숫자 일치 검증 ④ 이미 사용 중 | 수동 검증 (사이클마다 누락 위험) | 0원 (공개 저장소) | MS3 PWA 추가 시 빌드·배포 job 추가 |

### 출처

1. Tally 요금: https://tally.so/pricing — 무료로 폼·응답 무제한(공정 사용 가이드 내), Pro $24/월(브랜딩 제거·커스텀 도메인), Google Sheets·Webhook 연동 무료 (확인 2026-12-08)
2. PostHog 요금: https://posthog.com/pricing — 제품 분석 이벤트 월 1,000,000건, Feature Flag 요청 월 1,000,000건 무료, 카드 불필요, 프로젝트 1개·데이터 보존 1년 (확인 2026-12-08)
3. Google Sheets 한도: https://support.google.com/docs/answer/37603 — 스프레드시트당 최대 2,000만 셀 또는 100MB (확인 2026-12-08)
4. Apps Script 할당량: https://developers.google.com/apps-script/guides/services/quotas — 개인 계정 실행당 6분, 트리거 합계 하루 90분, 메일 수신자 하루 100명 (확인 2026-12-08)
5. GitHub Pages 한도: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits — 사이트 1GB, 월 100GB 대역폭 소프트 한도 (확인 2026-12-08)
6. 위치정보 규제: 「위치정보의 보호 및 이용 등에 관한 법률」 — MS0~MS2는 개인위치정보를 수집하지 않으므로 해당 의무 검토를 MS3 전으로 미룸. 적용 여부 **확인 필요** (법무 자문, `07-team.md`)

### ADR-1: MS0~MS1은 앱 없이 폼 + 시트 + 수동 매칭으로 운영

- 상황: 가장 위험한 가설 H2는 "매칭되면 실제로 나오는가"라는 오프라인 행동이다. 1인, 주 15시간, 예산 0원 [가정]
- 결정: Tally 폼과 Google Sheets로 Wizard of Oz 매칭을 운영한다. 앱·GPS·자동 매칭은 만들지 않는다
- 결과: 3일 안에 첫 매칭 가능. 대신 운영 시간이 주 8시간 들고, 매칭이 주 30건을 넘으면 운영이 병목이 된다
- 되돌릴 조건: MS1 통과 후 신청이 주 30건을 넘으면 MS2에서 Apps Script 자동 매칭으로 전환

## 3. 분석 · 실험 · Feature Flag

- 이벤트 수집: MS0~MS1은 Tally 응답과 매칭 시트 기록 — `04-requirements.md` §3 이벤트 표 기준 (`problem_survey_submitted`, `signup_submitted`, `match_sent`, `match_accepted`, `run_checked_in`, `rematch_requested`). MS2부터 PostHog로 같은 이름을 보낸다
- Feature Flag: MS2부터 PostHog — 리마인드 문구 A/B(전날 저녁 vs 당일 오전)를 신청자 50%씩 노출
- 지표 집계: 매칭 시트의 COUNTIFS로 M1~M3 자동 계산, 주 1회 리뷰. MS2에서 GitHub Actions로 시트 지표를 읽어 임계값 미달 시 Issue 생성 검토
- 코호트: 첫 신청 주차 기준, 첫 러닝 후 D14 재신청

## 4. 지금 하지 않을 것

| 하지 않을 것 | 다시 검토할 조건 |
|---|---|
| 네이티브 앱 (Flutter 스토어 출시) | PWA에서 M3 2주 재신청률 40% 이상이 2사이클 연속 확인된 뒤 |
| 연속 GPS 경로 수집 (러닝 기록) | 체크인 후기에서 "기록을 같이 보고 싶다"는 요청이 5회 이상 나올 때 |
| 실시간 위치 공유 | 안전 관련 요청이 3회 이상 나오고 위치정보 규제 자문을 마친 뒤 |
| 자동 매칭 알고리즘 (페이스·거리 가중치) | 신청이 주 30건을 넘어 수동 매칭이 주 8시간을 초과할 때 |
| 실제 결제 연동 | M5 사전 결제 신청률 20% 이상 확인 후 |
