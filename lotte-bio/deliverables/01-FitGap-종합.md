# 롯데 MES URS 137건 SAP DM Fit-Gap 분석

| 항목 | 내용 |
|---|---|
| 작성일 | 2026-07-29 |
| 기준일 | 2026-08-12 (판정 등급 불변 — URS-076 대응 방식을 POD 1.0 플러그인 확장으로 갱신) |
| 기준 릴리스 | SAP DM 2605 |
| 근거 | `docs/`(SAP 공식 문서), `analysis/테넌트-실사-결과.md`(테넌트 실측) |
| 분석 방법 | 기존 Fit-Gap 검증 방법론 적용 |

## 연동 전제와 확인 결과

Process Order는 DM에서 로컬로 생성할 수 없고, Goods Receipt(GR)는 외부 SAP ERP에서 배포한 오더에서만 처리할 수 있다. 따라서 본 분석은 ERP 연동을 필수 전제로 한다.

| 일자 | 확인 항목 | 확인 결과 | 판정 영향 |
|---|---|---|---|
| 2026-07-30 | ERP `Order Download` | `Completed` | 오더 연동 경로 정상 |
| 2026-07-31 | `LB01` ERP 자재 수신 | `B7F1/ERP001` 수신 | 플랜트 매핑 확인, URS-007 실현 `○` |
| 2026-08-01 | 칭량·캠페인 대응 방향 | 칭량오더를 생산오더별 1:1 Process Order로 운영(B안) | URS-043~046 재판정 반영 |
| 2026-08-04 | 칭량 실행 모델 확정 | 캠페인 = C1 그룹 스케줄링, **A안 — 생산오더 내 칭량 Phase** 채택. 별도 칭량오더(W-1~W-3) 소멸 | URS-043·044 Fit 재판정(`04-협의필요사항.md` §2) |
| 2026-08-12 | 칭량 POD 세대 확정 | `Weigh and Dispense Scale`(칭량 팝업·저울 수집)은 POD 1.0 `Material Consumption` 전용 — POD 2.0 플러그인 카탈로그 미제공. 칭량 POD = POD 1.0(POD Designer) | URS-076 확장을 POD 1.0 플러그인 확장으로 재설계(`13` §A1, `12` D-13-1). 판정 등급 영향 없음 |

ERP 연동·ERP 계산 경로 미확인으로 실현 `×`였던 14건 중 URS-007은 실증 완료로 `○`, 나머지 13건은 업무 데이터 준비가 필요하여 `△`로 반영했다.

**제품 제약 근거**

- Process Order 로컬 생성 제약: *"Create a **production order** manually"*, *"Edit production, **process**, and planned orders that have been **transferred from an external system**"* [`220-manage-orders.md`]
- GR 제약: *"Goods receipts can only be created for orders **distributed from an external SAP ERP**"* [`304-creating-goods-receipts.md`]

## 분석 전제

| 식별자 | 항목 | 확정 내용 |
|---|---|---|
| A-1 | 대상 솔루션 | SAP Digital Manufacturing |
| A-2 | ERP | SAP Cloud ERP(S/4HANA Cloud), 프로젝트 테넌트로 시연 |
| A-3 | EDMS·WMS·QMS 연계 | 시연 미포함. 해당 요구는 `조건부`로 판정 |
| A-4 | 라벨 발행 주체 | MES 발행. 칭량용기·잔량용기 라벨은 시연에 포함하고, 반제품·제품 라벨은 시연에서만 제외 |
| B-1 | 판정 축 | 프로젝트 테넌트의 실현 가능 영역을 `실현` 열에 표시 |
| C-4 | 판정 단위 | URS 137건 전체 |

## 판정 기준

| 등급 | 정의 |
|---|---|
| **Fit** | SAP DM 표준 기능·설정만으로 충족 |
| **Partial** | 표준 기능 기반 + 구성(Config) 또는 확장(POD 플러그인·BTP·CPI)으로 충족 |
| **Gap** | 표준 기능·설정으로 충족할 수 없어 별도 커스텀 개발이 필수 |
| **조건부** | 외부 시스템(EDMS·WMS·QMS) 연계 전제 — Phase 1 범위 밖 |
| **N/A** | 시스템 요구가 아님 |

**근거 등급**: `[확정]` 공식문서 원문 확인 / `[추정]` 문서 기반 판단, 실측 전 / `[미확인]` 근거 없음

**`실현` 열** (테넌트 실측 반영): **○** 지금 가능 / **△** 설정·데이터 구축 필요 / **×** 현재 불가(개발·확장 필요)

---

## 1. 일반 (URS-001~023) — 23건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 001 | 고유 ID·비밀번호 인증 | **Fit** | SAP Cloud Identity Services(IAS) 연동 | ○ | [확정] |
| 002 | 역할 기반 접근 권한 | **Fit** | Manage User Assignments · role template | ○ | [확정] |
| 003 | 생성·수정·삭제 전 활동 Audit Trail | **Partial** | 표준 변경이력 + **EBR Activity Log**. **전 활동 커버 범위는 검증 필요** | △ | [추정] `104-electronic-records.md` |
| 004 | 사용자ID·작업내용·시각 기록 | **Partial** | 표준 변경이력 + EBR Activity Log | △ | [추정] 전 활동 기록 범위 검증 필요 |
| 005 | ERP 라벨 바코드 인식 | **Fit** | POD 스캔 입력 | ○ | [확정] |
| 006 | 바코드 스캐너 라벨 검증 | **Fit** | Component Consumption 스캔 검증 | ○ | [확정] `303-consuming-materials.md` |
| 007 | ERP 자재마스터 수신 | **Fit** | Material Download (통합) | **○** | [확정] `LB01`에 ERP 자재 `B7F1/ERP001` 수신 실증 |
| 008 | ERP 배치정보 수신 | **Fit** | Batch 통합 | **△** | 연동 정상, `LB01` 배치 데이터 준비 필요 |
| 009 | ERP 생산오더 수신 | **Fit** | Process Order Download | **△** | **`Order Download = Completed` 실증**, `LB01` 시연 오더 준비 필요 |
| 010 | ERP 오더 상태 수신·반영 | **Fit** | 오더 상태 통합 | **△** | 연동 정상, 상태 왕복 시나리오 검증 필요 |
| 011 | ERP BOM 자재리스트 수신 | **Fit** | BOM Download | **△** | 연동 정상, `LB01` BOM 준비 필요 |
| 012 | 재고·작업현황 실시간 반영 | **Fit** | Floor Stock · 실행 상태 | △ | [확정] |
| 013 | 작업자 전자서명 | **Fit** | **Electronic Signature 플러그인**(자격증명+사유+코멘트) | ○ | [확정] `pod-1/061` |
| 014 | 지연·실패·누락 알람 | **Partial** | **Alerts 2.0**(Manage Alerts/Alert Configurations·Alert Service·Raise Alert 플러그인). **조건 정의 필요** | △ | [확정] `138-alerts-2-0.md` |
| 015 | ERP와 동일 소수점(셋째자리) | **Partial** | UoM 정밀도 설정 | △ | [미확인] 자릿수 설정 위치 |
| 016 | 허용오차 등 파라미터 설정 | **Fit** | **BOM 컴포넌트 `Lower/Upper Threshold`** | **△** | [확정] `192-phase-details.md` · 실사에서 필드 확인, BOM 컴포넌트 생성 후 입력 동작 검증 필요(실사 §2-3·§8) |
| 017 | 정해진 라벨 양식 출력(5종) | **Partial** | Manage Document Print Templates · Manage Printers · 자동/수동 인쇄 | △ | [확정] `072-printing.md` / 양식 5종은 **커스텀 템플릿** |
| 018 | Form 양식 생성(작업지시서) | **Partial** | 동일 인쇄 프레임워크 | △ | [추정] |
| 019 | Excel·PDF 출력 | **Partial** | 표준 목록 export + 인쇄 템플릿 | △ | [추정] 대상 화면별 상이 |
| 020 | UI 영어·한국어 | **Fit** | 다국어 지원 | ○ | [확정] |
| 021 | PM·엔지니어 한국어 대응 | **N/A** | **시스템 요구 아님 — 수행사 인력 요건** | — | 제안 인력 구성 사안 |
| 022 | 버전관리·마스터 변경이력 | **Partial** | 마스터별 버전(Recipe/BOM/Material) + 변경이력 | △ | [추정] 대상별 상이 |
| 023 | 21 CFR Part 11 · GAMP 5 준수 | **Partial** | **GxP "capable"이지 "certified" 아님. validation 책임은 고객** | △ | [확정] 규제백서 v4.0·QRS |

URS-007은 `LB01` ERP 자재 수신을 실증하여 실현 `○`로 판정했다. URS-008~011은 연동 경로를 확인했으나 배치·BOM·Process Order·상태 메시지별 시연 데이터 구축이 필요하여 `△`로 판정했다.

---

## 2. 재고관리 (URS-024~032) — 9건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 024 | 재고 최소 단위 관리 | **Fit** | Floor Stock · **Inventory ID** | ○ | [확정] `248-inventory-id.md` |
| 025 | **용기(Container) 단위 상세 조회** | **Fit** | **Inventory ID = 자재의 특정 인스턴스**. 상세는 자재마스터 `Data to Collect on Floor Stock Receipt` | ○ | [확정] `246-manage-floor-stocks.md` · 실사: **Individual 모드 확인** |
| 026 | 오더·칭량오더 예약 재고 별도 관리 | **Partial** | **DMC 재고의 `Order`·`Operation` 지정 필드**(실사에서 값 도움말 동작 확인). **ERP 재고는 read-only** | △ | [확정] 필드 실재 / [추정] "예약"과 동일 여부 |
| 027 | 분할용기(Sub-Container) 개별 표시 | **Fit** | 칭량 산출물이 별도 Inventory ID로 분리 | △ | [추정] 칭량 후 자동 생성 거동 미검증 |
| 028 | ERP 이동유형(Movement Type) 자동 적용 | **Fit** | 표준 goods movement 통합(261/311/411E 등) | **△** | [확정] `023-inventory-management-mode.md` / `LB01` 업무 설정 필요 |
| 029 | WIP 재고 공정 단계별 관리 | **Partial** | SFC 단위 진행 + Floor Stock | △ | [추정] |
| 030 | WIP·반제품 재고 구분 | **Partial** | 자재 유형·저장위치 구분 | △ | [추정] |
| 031 | 공정 종료 시 WIP 자동 투입 | **Partial** | Auto-assemble / Backflush | △ | [확정] `061-auto-assemble.md` 계열 / URS-100 서명과 병립 여부 협의 필요 |
| 032 | WIP 이동이력 공정 순서별 기록 | **Partial** | SFC genealogy · Inventory ID 추적 | △ | [추정] |

---

## 3. 스케줄링 (URS-033~041) — 9건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 033 | ERP 수신 오더 목록 확인 | **Fit** | Manage Orders | △ | [확정] 연동 경로 정상 / 시연 오더 준비 필요 |
| 034 | 생산시작일 기준 스케줄링 | **Fit** | Order Schedule · Forward/Backward Scheduling | △ | [확정] `231-forward-backward-scheduling.md` |
| 035 | 작업자 수동 스케줄 조정 | **Fit** | Scheduling Orders | △ | [확정] `232-scheduling-orders.md` |
| 036 | 중복 스케줄 알람 | **Partial** | Alerts 2.0 + 조건 정의 | △ | [추정] |
| 037 | 오더 지연 알람 | **Partial** | Alerts 2.0 + 조건 정의 | △ | [추정] |
| 038 | 스케줄 변경 전체 이력 | **Partial** | 변경이력 + Audit | △ | [추정] |
| 039 | 생산·칭량오더 목록 조회 | **Fit** | Manage Orders | △ | [확정] |
| 040 | **DS 반제품 공정 순서 일괄 관리** | **Gap** | **여러 오더를 묶는 표준 오브젝트 없음.** 오더 `Batch` 필드 + **커스텀 조회 위젯** | **×** | [확정] 실사: 필터·그룹핑 부재 → `13-구현지시-DM확장.md` |
| 041 | **DS 배치번호 동일 오더 Grouping** | **Gap** | 오더 `Batch` 필드 + 커스텀 조회 위젯 | **×** | [확정] 실사: 필터·그룹핑 부재 → `13-구현지시-DM확장.md` |

---

## 4. 스케줄링-칭량 (URS-042~050) — 9건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 042 | 오더별 진행 상황(예정/진행중/완료) | **Fit** | `ReleaseStatus`·`ExecutionStatus` | △ | [확정] Order MDO |
| 043 | **생산오더 기반 칭량오더 자동 생성** | **Fit** | **칭량을 생산오더 내 칭량 Phase로 운영**(A안 확정). 오더 수신 시 order-specific recipe에 칭량 Phase가 자동 포함되어 **별도 생성 자체가 불필요** | △ | [확정] `192-phase-details.md` / "칭량오더 = 칭량 Phase + 배차" 매핑은 **롯데 고객 확정(2026-08-10: "칭량오더 = 생산오더 하위 페이즈", B-2-9 해소)** |
| 044 | 생산오더 변경 시 칭량오더 자동 갱신 | **Fit** | 같은 오더라 스케줄 일체 — 별도 전파 구성 불필요 | △ | [확정] A안 구조(`04-협의필요사항.md` §2) |
| 045 | 칭량오더 수동 생성 | **Fit** | A안에서는 일상 경로의 "생성" 행위가 소멸하여 예외 경로로 축소. 재칭량은 Phase 반복 계량[확인 필요], 생산 무관 칭량(샘플·시험)은 ERP `COR1` 수동 생성 또는 DM 로컬 production order. DM `Manage Orders`의 Process Order 로컬 생성은 불가 | △ | [확정] `220-manage-orders.md` — *"Create a **production order** manually"* · *"Edit production, process, and planned orders that have been transferred from an external system"* / 수동 생성의 업무 실체는 B-2-8 회신으로 확정 |
| 046 | 칭량오더 스케줄 수동 조정 | **Fit** | **오더 스케줄 조정 표준** + 칭량 Phase 재배차(Resource Orchestration) | △ | [확정] `232-scheduling-orders.md` |
| 047 | 지정 칭량실로 스케줄링(위험물 구분) | **Partial** | Work Center/Resource 배정 + 자재 custom field | △ | [추정] |
| 048 | 칭량실별 가용/불가 설정 | **Partial** | Resource 상태 관리 | △ | [추정] |
| 049 | 가용 불가 칭량실 스케줄 제외 | **Partial** | Resource 상태 관리 | △ | [추정] |
| 050 | 칭량오더 확정 | **Fit** | 오더 Release + **칭량 Phase 배차(Dispatch)가 "확정" 역할** | △ | [확정] `233-releasing-orders.md` / 의미 매핑은 롯데 협의 |

### 칭량 실행 판정 로직 (A안 — 2026-08-04 확정)

칭량은 별도 칭량오더 없이 생산오더 레시피의 첫 Phase(`Weighing Relevant = Yes`)로 실행한다(A안). URS의 "칭량오더"는 칭량 Phase + 칭량실 배차(Dispatch)로 매핑한다. 여러 오더의 통합 범위는 칭량 Phase의 순서화·배차·모니터링으로 한정하며, 통합 물리 칭량은 본 판정에서 가정하지 않는다.

| 구분 | 업무 로직 |
|---|---|
| 입력 | ERP Process Order 다운로드 — order-specific recipe에 칭량 Phase 자동 포함 |
| 판정 | 칭량 Phase의 `Weighing Relevant`와 배차 상태를 확인. 특정 생산오더에 예약되지 않은 floor stock은 어떤 ERP 오더에서도 소비 가능 |
| 처리 결과 | 칭량 Phase에서 계량·원자재 배치 분할·용기별 Inventory ID 생성, 같은 오더의 투입 Phase에서 Component Consumption으로 소비 전기 |
| 예외·미결 | 칭량 Phase에서 소비 전기 없이 계량·분할이 가능한지 미검증 — 리허설 실측. 불가하면 소비 전기를 칭량 시점으로 이동(같은 오더 내 처리라 이중 전기 없음) |
| 재판정 조건 | 캠페인 = C3(통합 칭량·배분) 판명 시 URS-043~046 재판정. ~~롯데가 독립 칭량오더 라이프사이클 고집~~ 조건은 **2026-08-10 고객이 하위 페이즈 방식을 확정해 해소** |

판정 근거는 `192-phase-details.md`·`026-floor-stock-consumption.md`이며, 현재 결정은 `04-협의필요사항.md` §2와 `README.md` §3에 따른다. **B-2-9(칭량오더 개념 수용성)은 2026-08-10 롯데 회신으로 해소됐다** — Q5 답변 *"칭량오더는 생산오더의 하위 페이즈"* → A안 고객 확정(`source/mail-롯데-생산칭량프로세스-회신.md`). 남은 검증 포인트는 B-3-1(캠페인 작업방식)뿐이며, 같은 메일의 SAP 캠페인 정의("오더 묶어 셋업타임 지정")가 (a)/C1과 정합해 C3 가능성은 낮다. DM 로컬 production order를 칭량오더로 쓰는 안(C안)은 검토 후 기각했다 — Create Order API의 로컬 생성 미지원(SAP Note 3637561·3659622), 로컬 오더 GR 불가, ERP 자재 수동 DMC 재고 불가(`04` §2.4).

**남은 구성·실측 항목**

| 항목 | 대상 URS | 구성 방식 |
|---|---|---|
| 칭량 Phase 계량·분할 동작(소비 전기 없이) | 043~052 실행 | 리허설 실측(`10A` §8) |
| 여러 생산오더의 칭량 Phase 순서화·배차·모니터링 | 롯데 시연 요청 ④ | Cloud ERP `Capacity Scheduling Table` + DM `Resource Orchestration` |

상세 흐름은 `02-기능프로세스-정의서.md` §4-1, `03-시연시나리오.md` 장면 5, `06-캠페인-연동-질의대응.md`를 참조한다.

---

## 5. 칭량작업 (URS-051~077) — 27건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 051 | 칭량오더 확정 시 작업지시서 자동 생성 | **Partial** | 인쇄 템플릿 + 오더 Release·칭량 Phase 배차 트리거 | △ | [추정] |
| 052 | 확정·지시서 생성된 자재만 칭량 | **Fit** | 오더 컴포넌트 검증 | △ | [확정] |
| 053 | 지정 절차 순서대로 작업 | **Fit** | **Recipe Phase 순차 실행**(레시피는 linear sequence) | ○ | [확정] `191-manage-recipes.md` |
| 054 | MES 내 SOP 열람 | **조건부** | Work Instruction(문서 링크·첨부). **EDMS 연동은 범위 밖** | △ | [확정] 기능 / A-3 |
| 055 | 작업 전·후 점검 체크리스트 | **Fit** | **Data Collection Group** | ○ | [확정] |
| 056 | 기준 미충족 저울 사용 차단 | **Gap** | **교정 이력 관리 표준 기능 없음.** Resource 상태로 부분 대응 가능하나 만료 판정은 커스텀 | × | [추정] |
| 057 | 자재 바코드 스캔·선택 | **Fit** | Component Consumption 스캔 | ○ | [확정] `303` |
| 058 | 불일치 시 칭량 진행 불가 | **Fit** | 컴포넌트 검증 차단 | ○ | [확정] |
| 059 | 미포함 자재 스캔 시 오류 | **Fit** | 컴포넌트 검증 차단 | ○ | [확정] |
| 060 | 자재마스터 칭량 구분자 검증 | **Partial** | Material custom field + 검증 로직 | △ | [추정] |
| 061 | Scale·Balance 선택 | **Fit** | **Resource 선택 + Asset Connectivity** | △ | [확정] `303` / 자산 등록 필요 |
| 062 | **저울 연동 중량 자동 수집** | **Fit** | **Weigh and Dispense** — Manage Asset Connectivity + Production Connector + Automatic Triggers | △ | [확정] `303` / `LB01` Mock Asset 구성 필요 |
| 063 | 허용오차 초과 시 진행 불가 | **Partial** | BOM 허용오차는 경고만 표시하고 차단하지 않음. 강제 차단은 커스텀 액션 필요(URS-076과 동일 패턴) | △ | [확정] *"this warning **isn't enforced** and you can still choose Proceed"* `170-adding-bom-components.md` · *"threshold values are **only indicative**"* `329-using-post-production-reporting-pod.md` |
| 064 | Container·Tare·Net·Gross 기록·표시 | **Fit** | **Weigh Material 팝업**(Set Zero/Set Tare, Tare/현재중량 인디케이터) | △ | [확정] `pod-1/106-material-consumption.md` |
| 065 | 작업자ID·작업시간 자동 기록 | **Fit** | 표준 실행 기록 | ○ | [확정] |
| 066 | **칭량 시 이중 전자서명**(작업자·검토자) | **Partial** | Electronic Signature 플러그인. `SFC·operation activity·reason` 조합당 1회 제약으로, 서명 사유를 달리해 2회 구성 | △ | [확정] `pod-1/061` |
| 067 | 중량 기준 용기별 라벨 발행 | **Partial** | 인쇄 템플릿 + Inventory ID | △ | [확정] 프레임워크 / 템플릿 커스텀 |
| 068 | 잔량 라벨 발행 | **Partial** | 인쇄 템플릿 + Inventory ID | △ | [확정] 인쇄 프레임워크 / 템플릿 커스텀 |
| 069 | 저울 결과값 수정 불가 | **Fit** | 자동 수집 값 read-only | △ | [추정] |
| 070 | 라벨 발행 정보 기록 | **Fit** | **Reprint Documents**(인쇄 이력 조회) | △ | [확정] `131-reprint-documents.md` |
| 071 | 재발행 사유·발행자 추적 | **Partial** | Reprint Documents + 사유 입력 구성 | △ | [추정] |
| 072 | 칭량 결과 BOM 요구량 실시간 비교 | **Fit** | **Component Consumption List** — 진행 바 + **과소/과다 색상 강조** | ○ | [확정] `pod-2/059` |
| 073 | 칭량 결과 MES 실시간 반영 | **Fit** | 표준 소비 기록 | ○ | [확정] |
| 074 | 칭량 결과 ERP 실시간 반영 | **Fit** | goods issue 통합 | **△** | [확정] 기능 / 역방향 업무 시나리오 검증 필요 |
| 075 | DS·오더 기준 칭량 보고서 | **Partial** | Insights(MDO) 또는 커스텀 조회 | × | [추정] |
| 076 | 동일 자재·배치 아니면 동시 칭량 불가 | **Gap** | **동시 작업 배타 제어 표준 없음** — 칭량실 단위 잠금은 커스텀 | × | [추정] |
| 077 | 가용 상태 아닌 자재 칭량·인수인계 금지 | **Fit** | 재고 상태(Stock Type) 기반 차단 | △ | [확정] |

### 강제 차단 요구 확인 로직

강제 차단을 요구하는 URS는 12건이다: URS-056·058·063·069·077·081·090·092·096·101·116·118. SAP DM의 일부 검증은 진행을 막는 차단이 아니라 경고만 표시하므로, 시연 데이터로 차단 여부를 구분해야 한다.

| 구분 | 확인 방법 |
|---|---|
| 입력 | 차단 조건을 만족하지 못하는 자재·재고·수량·상태 데이터로 처리 시도 |
| 판정 | 시스템이 경고만 표시하는지, 후속 처리를 중단하는지 확인 |
| 처리 결과 | 후속 처리가 중단되면 표준 차단으로 인정 |
| 예외 처리 | 경고만 표시되면 A1과 같은 실행 전 검증 확장 패턴으로 강제 차단 보완(본사업 후속, `13` §A1) |

URS-056은 저울 교정 이력 관리 표준 기능이 없어 Gap으로 분류했다. URS-081은 DM 검증이 아니라 PDF 출력물의 편집 불가 속성을 인쇄 템플릿·출력 포맷으로 확인하는 항목이다. 나머지 항목은 현재 판정을 유지하되, 테넌트 실측 결과에 따라 커스텀 보완 여부를 확정한다. 구현 패턴은 `13-구현지시-DM확장.md` §A1을 참조한다.

---

## 6. 인수인계 (URS-078~084) — 7건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 078 | 바코드 스캔 인수인계 | **Partial** | **"인수인계"라는 표준 트랜잭션 없음.** 재고 이동(CHG-INVENTORY)+스캔으로 구성 | △ | [추정] |
| 079 | 인수·인계자 전자서명 | **Fit** | Electronic Signature | △ | [확정] |
| 080 | 인수인계 자재리스트 화면 확인 | **Partial** | Floor Stock 목록 또는 커스텀 화면 | △ | [추정] |
| 081 | PDF 출력·수정 불가 | **Partial** | 인쇄 템플릿 | △ | [추정] |
| 082 | 권한 없는 사용자 인계 제한 | **Fit** | 역할 기반 권한 | ○ | [확정] |
| 083 | 인수인계 기록 Audit trail | **Partial** | 재고 이동 이력 | △ | [추정] |
| 084 | 단위 변환(기본/출고) | **Fit** | **Alternate UoM 지원**(소비·GR 모두) | △ | [확정] `303`·`pod-2/059` |

---

## 7. 생산오더 자재투입 (URS-085~105) — 21건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 085 | 오더별 투입 자재 리스트 | **Fit** | Component List / Planned BOM | ○ | [확정] |
| 086 | 바코드 스캔 투입(공정별) | **Fit** | Component Consumption(Phase 단위) | ○ | [확정] |
| 087 | 지정 자재 vs 스캔 자재 검증 | **Fit** | 표준 검증 | ○ | [확정] |
| 088 | **자재 중복 투입 방지** | **Fit** | **Inventory ID 단위 소비** → 동일 용기 재투입이 구조적으로 불가 | ○ | [추정] 구조상 성립, 오류 메시지 미검증 |
| 089 | 미지정 자재 스캔 시 알람 | **Fit** | 검증 오류 메시지 | ○ | [확정] |
| 090 | 미지정 자재 투입 차단 | **Fit** | Component Consumption 표준 검증 | ○ | [확정] |
| 091 | 유효기간 임박 알람(14일 전) | **Partial** | SLED + Alerts 2.0 조건 | △ | [추정] |
| 092 | 유효기간 만료 자재 투입 차단 | **Partial** | SLED 기반 차단 구성 | △ | [추정] |
| 093 | BOM 대비 과다·과소 알람 | **Fit** | **`Lower/Upper Threshold` + Component Consumption List 색상** | ○ | [확정] `192`·`pod-2/059` |
| 094 | 특정 자재 BOM 초과 허용 설정 | **Fit** | 컴포넌트별 허용오차 값 | ○ | [확정] |
| 095 | 재고 부족 알람 | **Partial** | Alerts 2.0 + 재고 조건 | △ | [추정] |
| 096 | 재고 부족 시 진행 차단 | **Partial** | Alerts 2.0 + 재고 조건 | △ | [추정] |
| 097 | 투입 수량 재고 자동 차감 | **Fit** | 표준 소비 | ○ | [확정] |
| 098 | 차감 재고 ERP 반영 | **Fit** | goods issue 통합 | **△** | 역방향 업무 시나리오 검증 필요 |
| 099 | 투입 취소 시 ERP 재고 복구 | **Fit** | Component Removal / 취소 통합 | **△** | [확정] `028-component-removal.md` / 취소 시나리오 검증 필요 |
| 100 | 자재 투입 시 전자서명 | **Fit** | Electronic Signature | △ | [확정] |
| 101 | 미투입 시 다음 공정 불가 | **Partial** | Phase 완료 조건 구성 | △ | [추정] |
| 102 | 투입량 0인 경우 사유+서명 후 진행 | **Partial** | 서명 플러그인 + 사유 | △ | [추정] |
| 103 | 오더별 투입 자재 요약 리포트 | **Partial** | Insights 또는 커스텀 | × | [추정] |
| 104 | 자재투입 진행 상황 화면 | **Fit** | Component Consumption List | ○ | [확정] |
| 105 | 오더 단위 투입 내역 조회·관리 | **Fit** | Component Consumption List | ○ | [확정] |

---

## 8. 생산 Fail (URS-106~109) — 4건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 106 | 생산 중단 시 공정 중단 | **Fit** | SFC Hold / 상태 변경 | ○ | [확정] |
| 107 | 중단 중에도 투입·실적·입고 진행 | **Partial** | **Hold 상태에서 허용 범위 구성 필요.** 요구 해석 확정 선행(`analysis/urs.md` **C-4** / 본 문서 §13-5) | △ | [추정] |
| 108 | 반납 자재 정보 등록 | **Fit** | **Floor Stock Return**(RTN-INV_CHANGE) | △ | [확정] `027-floor-stock-return-scrap.md` |
| 109 | 반납자재 ERP 인터페이스(이동예약) | **Fit** | 반품 통합 | **△** | 이동예약 매핑·시나리오 검증 필요 |

---

## 9. 생산오더 실적등록 (URS-110~112) — 3건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 110 | 반제품·제품 실적 등록 | **Fit** | Goods Receipt / Quantity Confirmation | ○ | [확정] `300-posting-quantity-confirmation.md` |
| 111 | **작업공수 반영**(Machine/Labor/QM/QC, 자동·수동) | **Partial** | Labor Time Recording · Activity Confirmation. **4종 구분은 구성 필요** | △ | [추정] |
| 112 | 실적 정보 ERP 전송 | **Fit** | 실적 통합 | **△** | 역방향 실적 시나리오 검증 필요 |

---

## 10. 생산오더 마감 (URS-113~120) — 8건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 113 | 오더 진행 상태 실시간 관리 | **Fit** | `ExecutionStatus` | ○ | [확정] |
| 114 | 상태별 오더 조회 | **Fit** | Manage Orders 필터 | ○ | [확정] 실사: 상태 필터 존재 |
| 115 | 마감 전 필수 작업 완료 확인 | **Partial** | 완료 조건 구성 | △ | [추정] |
| 116 | 미완료 시 마감 불가 | **Partial** | 완료 조건 구성 | △ | [추정] |
| 117 | 마감 시 특이사항 기록(Deviations/Comments/Attachments) | **조건부** | **EBR Document Table·Activity Log**로 상당 부분 대응. QMS 연동은 범위 밖 | △ | [확정] `104` / A-3 |
| 118 | 마감된 오더 변경 불가 | **Fit** | 오더 상태 잠금 | ○ | [확정] |
| 119 | 마감 후 수정·재마감 시 사유+서명 | **Partial** | 서명 + 상태 되돌리기 구성. **URS-118과 경계 정의 필요**(`analysis/urs.md` **C-1** / 본 문서 §13 항목 4) | △ | [추정] |
| 120 | 생산수율·Loss 계산 | **Partial** | 수량 필드 기반 산출(`QuantityToBuild`·`Delivered`·`Scrapped`). **계산·표시는 구성/커스텀** | △ | [추정] |

---

## 11. 제품 입고 (URS-121~137) — 17건

| URS | 요구 요약 | 판정 | 대응 SAP DM 기능 | 실현 | 근거 |
|---|---|---|---|---|---|
| 121 | 마감 후 입고 화면 | **Fit** | Goods Receipt 플러그인 | ○ | [확정] |
| 122 | 입고 용기 수 관리 | **Fit** | Inventory ID 단위 | ○ | [확정] |
| 123 | 용기 단위 입고·수량 관리 | **Fit** | Inventory ID 단위 | ○ | [확정] |
| 124 | 실적량 vs 용기 합계 불일치 알람 | **Partial** | Alerts 2.0 + 검증 로직 | △ | [추정] |
| 125 | 반제품 배치번호 ERP 동기화 | **Fit** | **Batch Management**(배치번호 생성·ERP 동기화) | **△** | [확정] `052-batch-management.md` / `LB01` 배치 설정 필요 |
| 126 | **제품 배치번호 = ERP 배치 + 용기번호** | **Partial** | **권고: 배치 1개 + 용기는 Inventory ID.** 현행 유지 시 Next Numbers 패턴 | △ | [확정] 근거 / 답변초안 A6 |
| 127 | 입고 시 유효기간 설정 | **Fit** | 배치 SLED | △ | [확정] `056-production-date-and-sled-of-batch.md` |
| 128 | 자재마스터 기준 유효기간 자동 기입 | **Partial** | DM은 SLED를 계산하지 않으며 ERP가 계산 | **△** | [확정] 연동 정상 / ERP 자재마스터·GR 시나리오 준비 필요 |
| 129 | 유효기간 수기 입력 | **Partial** | 배치 특성 입력 | △ | [추정] |
| 130 | 반제품 라벨 MES 발행 | **Partial** | 인쇄 템플릿(GR 라벨) | △ | [확정] `073-manual-printing.md` |
| 131 | 제품 라벨 MES 발행 | **Partial** | 인쇄 템플릿(GR 라벨) | △ | [확정] `073-manual-printing.md` |
| 132 | 용기별 라벨 발행 | **Partial** | 인쇄 템플릿 + Inventory ID | △ | [추정] |
| 133 | 입고 ERP 재고 반영 | **Fit** | GR 통합 | **△** | 역방향 GR 시나리오 검증 필요 |
| 134 | 검사설정에 따른 재고 상태 결정 | **Partial** | Stock Type(품질검사/가용) 구성 | △ | [추정] |
| 135 | **보관조건별 노출시간 계산** | **Gap** | **표준 기능 없음.** 배치 특성에 구간 타임스탬프 누적 설계 | × | [확정] SLED 미계산 / 답변초안 A7 |
| 136 | 배치별 입고 내역 조회 | **Partial** | Batch 조회 + 커스텀 | △ | [추정] |
| 137 | 동일 오더 복수 배치 한 화면 조회 | **Gap** | **오더 그룹 조회 부재**(URS-040·041과 동일 원인) | × | [확정] 실사 |

---

## 12. 요약 통계

### 12-1. 판정 분포 (137건)

| 판정 | 건수 | 비율 |
|---|---:|---:|
| Fit | 74 | 54% |
| Partial | 54 | 39% |
| Gap | 6 | 4% |
| 조건부 | 2 | 1% |
| N/A | 1 | 1% |
| **합계** | **137** | **100%** |

Fit과 Partial을 합치면 128건(93%)이다. 칭량을 생산오더 내 칭량 Phase로 운영하는 A안 확정(2026-08-04)을 반영하여 URS-043·044를 Partial에서 Fit으로 재판정했다.

### 12-2. Gap 6건

| URS | 요구 | 대응 방식 | 현재 상태 | 확정 필요 항목 |
|---|---|---|---|---|
| 040·041 | DS 배치번호 기준 오더 그룹 조회 | POD 위젯 `OrderGroupList` | 명세 확정(`13-구현지시-DM확장.md` §1~§5) | 정렬 기준 M-1 |
| 137 | 동일 오더의 복수 배치를 한 화면에서 조회 | 동일 위젯의 오더별 용기 하위 목록(`13` §3-5-1) | 명세 확정 | 용기 목록 조회 경로 M-6 |
| 056 | 저울 교정 만료 자동 차단 | Resource custom field 우회 권고 | 협의 중(`04-협의필요사항.md` §7) | 교정 이력 출처와 차단 기준 |
| 076 | 동일 자재·배치가 아니면 동시 칭량 불가 | POD 1.0 플러그인 확장(칭량 POD가 POD 1.0 — `Weigh`는 POD 2.0 미제공). Phase List `ON_PRESS_START_PHASE` 개입, 진행 중 작업 조회 후 표준 시작 미호출로 차단 | 명세 확정(`13` §A1) | 배치 취득 M-A4, 실시간 조회 경로 M-A7, 차단 지점 M-A8 |
| 135 | 보관조건별 노출시간 계산 | 배치 특성에 구간 타임스탬프를 누적하는 커스텀 설계 | 미해결(`05-고객제안요청-답변초안.md` A7) | WMS 입고 시각 연계 범위 |

URS-040·041·137은 POD 2.0 위젯, URS-076은 POD 1.0 플러그인 확장으로 대응하며, 개발 착수 전에 M-1·M-6·M-A4·M-A7·M-A8을 확정해야 한다. URS-056은 Resource custom field 우회를 검토 중이다. URS-135는 DM에 표준 누적·계산 기능이 없고 구간 종료 시각이 WMS에 있어, 커스텀 계산 방식과 WMS 연계 범위를 함께 결정해야 한다.

### 12-3. 실현 가능성 (시연 테넌트 기준, B-1)

| 실현 | 건수 | 의미 |
|---|---|---|
| ○ 지금 가능 | 37 | 데이터를 준비하면 시연 가능 |
| △ 설정·구축 필요 | 91 | 마스터·POD·인쇄 템플릿·`LB01` ERP 업무 데이터 구축 및 검증 필요 |
| × 현재 불가 | 8 | 커스텀 또는 조회·리포트 확장 필요 |
| — (N/A) | 1 | URS-021(인력 요건) |

**× 8건 내역**

| 원인 | 건수 | URS |
|---|---|---|
| 커스텀 개발 필요(Gap) | 6 | 040·041·056·076·135·137 |
| 조회·리포트 확장 필요 | 2 | 075·103 |

ERP 연동 경로를 확인한 14건 중 URS-007은 `○`, 업무 데이터 준비가 필요한 나머지 13건은 `△`다. 현재 `×` 8건은 ERP 연동이 아니라 커스텀·조회 확장 범위다.

### 12-4. 카테고리별 분포

| 카테고리 | 건수 | Fit | Partial | Gap | 기타 |
|---|---|---|---|---|---|
| 일반 | 23 | 13 | 9 | 0 | N/A 1 |
| 재고관리 | 9 | 4 | 5 | 0 | — |
| 스케줄링 | 9 | 4 | 3 | **2** | — |
| 스케줄링-칭량 | 9 | 6 | 3 | 0 | — |
| 칭량작업 | 27 | 16 | 8 | 2 | 조건부 1 |
| 인수인계 | 7 | 3 | 4 | 0 | — |
| 생산오더 자재투입 | 21 | 14 | 7 | 0 | — |
| 생산 Fail | 4 | 3 | 1 | 0 | — |
| 생산오더 실적등록 | 3 | 2 | 1 | 0 | — |
| 생산오더 마감 | 8 | 3 | 4 | 0 | 조건부 1 |
| 제품 입고 | 17 | 6 | 9 | **2** | — |
| **합계** | **137** | **74** | **54** | **6** | **3** |

칭량작업은 27건 중 16건(59%), 자재투입은 21건 중 14건(67%)이 Fit이다. 남은 Gap은 스케줄링 2건(040·041), 칭량작업 2건(056·076), 제품 입고 2건(135·137)이며, URS-040·041·137은 `OrderGroupList` 위젯으로 대응한다.

---

## 13. 협의 및 확정 필요 사항

| # | 사안 | 현재 결정 | 확인·결정 필요 사항 |
|---|---|---|---|
| 1 | 칭량 실행 모델(URS-043~046) | **A안 확정(2026-08-04) · 고객 확정(2026-08-10)** — Fit 4건. 생산오더 내 칭량 Phase로 운영, 별도 칭량오더 소멸. 롯데가 "칭량오더 = 생산오더 하위 페이즈" 확정 회신 | B-2-9 해소. 남은 검증은 B-3-1(캠페인 C3 여부)뿐이며 SAP 캠페인 정의상 C1 정합, C3 판명 시에만 재판정 |
| 2 | 이중 전자서명(URS-066) | Electronic Signature의 `SFC·operation activity·reason` 조합당 1회 제약을 반영 | 작업자·검토자의 서명 사유를 서로 다르게 등록 |
| 3 | SLED 계산 주체(URS-128) | DM이 아니라 ERP에서 계산 | ERP 자재마스터의 계산 규칙 확정 |
| 4 | 마감 후 변경(URS-118·119) | URS-118은 마감 후 변경 불가, URS-119는 사유·서명 후 재마감 요구 | 변경 불가 상태와 예외적 재마감 허용 조건 구분 |
| 5 | 공정 중단 상태(URS-107) | SFC Hold로 중단 | 중단 중 자재투입·실적등록·입고의 허용·차단 범위 |
| 6 | 저울 교정 이력 출처(URS-056) | DM 표준 교정 이력 관리 기능 없음 | 교정 정보 원천, 만료 기준, 차단 시점 확정 |

---

## 14. 다음 단계

| 순서 | 작업 | 완료 기준 |
|---:|---|---|
| 1 | §13 번호 2~6을 고객·SAP와 협의하고, 번호 1의 프로세스를 롯데에 확인 | 서명 사유, SLED 규칙, 마감·중단·교정 기준이 문서화되고 칭량 Phase 방식(A안)에 롯데 확인을 받음 |
| 2 | `[추정]` 판정을 시연 데이터로 실측 | 경고·차단 여부와 표준 기능 범위가 기록됨 |
| 3 | `LB01` 배치·BOM·Recipe·Process Order 데이터를 구축하고 잔여 `△` 13건의 메시지·SLED를 검증 | 업무별 왕복 메시지와 ERP SLED 계산 결과가 확인됨 |
| 4 | 칭량·자재투입 영역을 시연 시나리오에 반영 | 표준 기능과 확장 범위가 장면별로 구분됨 |
