# 저울 연동 진단 — 칭량 POD `Weigh` 버튼 비활성

| 항목 | 내용 |
|---|---|
| 최초 작성일 | 2026-08-06 |
| 기준일 | 2026-08-06 |
| 대상 | SAP DM 설정 담당 |
| 상위 문서 | [`12-설정지시-DM.md`](12-설정지시-DM.md) D-7·D-13 |
| 목적 | 칭량 POD Material Consumption의 `Weigh` 버튼이 표시되지 않거나 비활성일 때 원인을 특정합니다. |
| 관련 실측 | [`15-실측계획-1순위.md`](15-실측계획-1순위.md) T1-3 |

근거 등급은 `[확정]`(SAP 공식 문서 원문), `[추정]`(표준 동작 추정, 실측 필요)으로 표기합니다.

---

## 1. 먼저 확인할 전제

`Weigh` 버튼은 독립 기능이 아니라 **Weigh and Dispense Scale이 활성화된 상태에서만 나타나는 버튼**입니다. `[확정]`

> *"Choose **Weigh** if you have enabled Weigh And Dispense Scale for Material Consumption. For more information, see Prerequisites."*
> — `docs/sap-digital-manufacturing-execution/303-consuming-materials.md`

따라서 버튼 자체를 켜는 설정은 없습니다. 전제조건 8종이 모두 충족되면 나타나고, 하나라도 빠지면 나타나지 않습니다. 개별 설정을 찾기보다 아래 순서로 미충족 단계를 특정하는 편이 빠릅니다.

**EWM 통합 시스템에서는 지원되지 않습니다.** `[확정]` 대상 플랜트가 EWM 통합이면 이 기능은 사용할 수 없고 수기 입력으로 전환해야 합니다.

---

## 2. 5분 진단 — 빠른 경로

원인 빈도가 높은 순서입니다. 위에서부터 확인하고, 하나가 미충족이면 그 지점에서 멈추고 조치합니다.

| 순서 | 확인 | 앱·위치 | 정상 값 |
|---:|---|---|---|
| 1 | POD 알림 구독 | `POD Designer` → 대상 Order POD → `Configure Notifications` | `Weigh and Dispense Scale` 체크됨 |
| 2 | 저울 지표 매핑 | `POD Designer` → Details → Material Consumption → Settings(톱니) | 지표 7종이 실제 Asset 지표명으로 채워짐 (§5) |
| 3 | Automatic Trigger 상태 | `Manage Automatic Triggers` | 상태 `Current` (§4) |
| 4 | Production Process | `Production Process Designer` | `Weigh and Dispense Scale Read` 서비스를 소비하는 프로세스가 배포됨 |
| 5 | 오더 Phase의 칭량 플래그 | `Manage Routings/Recipes` → 해당 **오더** Phase → Phase Details | `Weighing Relevant = Yes` (§3-2 주의) |
| 6 | Resource–Asset–Work Center 연결 | `Manage Resources` / `Manage Work Centers` | `SCALE-01`에 Asset ID 배정, `SCALE-01`이 `LBWGH01`에 배정 |

1·2번은 2026-08-06 이전 `12` D-7 절차에 없던 항목입니다. 기존 지시서대로만 설정했다면 이 두 가지가 누락된 상태입니다.

---

## 3. 전제조건 8종 점검표

`303-consuming-materials.md` Prerequisites 원문 순서입니다. `[확정]`

### 3-1. 점검표

| # | 요구사항 | 앱 | 확인 위치 | 미충족 시 증상 | 확인 |
|---:|---|---|---|---|:---:|
| 1 | `Weigh and Dispense Scale Read` 서비스를 소비하는 Production Process 정의·배포 | `Production Process Designer` | 프로세스 목록에서 배포 상태 | 버튼 미표시. 저울 값 요청 경로 자체가 없음 | ☐ |
| 2 | Production Connector 연결 정의 | `Configure Production Connectivity` | 커넥터 목록·통신 상태 | 버튼 미표시. Trigger가 `Deployed (disconnected)` | ☐ |
| 3 | 저울 Asset 등록(지표 정의 포함) | `Manage Asset Connectivity` | Asset 상세의 Asset Type·Shop Floor System·Indicator | 버튼 미표시 또는 값 미수신 | ☐ |
| 4 | 1번 프로세스를 커넥터에 연결하고 지표 변화 Trigger 배포 | `Manage Automatic Triggers` | 트리거 상태 | 버튼은 떠도 중량이 갱신되지 않음 | ☐ |
| 5 | POD Designer 지표 매핑 + `Configure Notifications` 체크 | `POD Designer` | Material Consumption Settings, Configure Notifications | **버튼 미표시 또는 동작 불가** | ☐ |
| 6 | 저울 Resource를 칭량 Work Center에 배정 | `Manage Work Centers` | `LBWGH01`의 Resource 목록 | 팝업에서 선택 가능한 Scale이 없음 | ☐ |
| 7 | 3번 Asset ID를 해당 Resource에 배정 | `Manage Resources` | `SCALE-01` 상세 | Scale 선택은 되나 값이 오지 않음 | ☐ |
| 8 | 해당 **오더 Phase**의 `Weighing Relevant = Yes` | `Manage Routings/Recipes` | Phase Details 일반정보 | 버튼 미표시 | ☐ |

### 3-2. 8번 항목의 함정 — 마스터 레시피만 바꾼 경우

공식 문서는 8번을 *"for the required **order** phase"*로 기술합니다. `[확정]` 그리고 이 플래그는 **오더 다운로드 시점에** 마스터 레시피에서 Order-Specific Recipe로 복사됩니다. `[확정]`

> *"Work instructions, data collection groups, and the weighing relevant flag assigned to master recipes are copied to order-specific recipes **during the order download**."*
> — `docs/sap-digital-manufacturing-execution/191-manage-recipes.md`

따라서 **오더가 이미 DM에 내려온 뒤에 마스터 레시피의 플래그를 `Yes`로 바꿔도 기존 오더에는 반영되지 않습니다.** `[확정]` 조치는 둘 중 하나입니다.

| 상황 | 조치 |
|---|---|
| 기존 오더로 시연·실측해야 함 | 해당 오더의 Order-Specific Recipe Phase에서 직접 `Yes`로 보정 |
| 오더를 다시 만들 수 있음 | 마스터 레시피를 `Yes`로 고친 뒤 ERP에서 오더를 재전송 |

`10A-시연-ERP-마스터설정.md` §6-3에 이미 "DM에 다운로드된 Order-Specific Recipe에서 `Yes`가 되는 것이 합격 기준"으로 정의되어 있습니다. 마스터에서 `Yes`인 것만 확인하고 넘어가지 않습니다.

### 3-3. Material Consumption 자체의 공통 전제

`Weigh` 이전에 Material Consumption 탭 자체가 동작해야 합니다. 아래는 `303` Prerequisites의 앞부분입니다. `[확정]`

| 요구사항 | 확인 위치 | 미충족 시 증상 | 확인 |
|---|---|---|:---:|
| `Production_Operator` 롤 보유 | 사용자 권한 | 소비 액션 전반이 비활성 | ☐ |
| `COLLABORATION_GOODS_ISSUE_CONFIRMATION` → `GOODS_ISSUE_CONFIRMATION` 매핑 | `Manage Collaboration Links` | 소비 전기 실패 | ☐ |
| ERP에서 재고 다운로드 완료 | `Manage Floor Stocks` | 소비 대상 배치가 없음 | ☐ |
| 사용자에게 Work Center 배정 | `Manage User Assignments` | **배정된 Work Center에서만 소비 전기 가능** — 미배정 시 비활성 | ☐ |

마지막 항목은 놓치기 쉽습니다. `LBWGH01`이 시연 계정에 배정되어 있는지 확인합니다.

---

## 4. Automatic Trigger 상태 해석

`Manage Automatic Triggers`의 상태로 커넥터 연결 문제를 구분할 수 있습니다. `[확정]` 근거: `docs/sap-digital-manufacturing-production-process-designer/047-manage-automatic-triggers.md`

| 상태 | 의미 | 조치 |
|---|---|---|
| `Current` | 배포 후 활성화됨 — **정상** | — |
| `Deployed` | 런타임에 전달됐으나 미활성 | `Synchronize` 실행 |
| `Deployed (disconnected)` | **Production Connector가 DM에서 도달 불가** | 전제조건 2번 재확인. 커넥터 기동·네트워크 확인 후 `Synchronize` |
| `Deployed (unauthorized)` | 커넥터 버전이 2.0 미만이거나 사용 권한 없음 | 커넥터 버전·권한 확인 |
| `Deployed (not found)` | 연결된 커넥터에 구독이 없음 | 트리거 삭제 후 재생성 |
| `Failed` | 배포 실패 | 구성 오류 수정 후 재배포 |
| `Awaiting Deployment` | 배포 그룹 제출됨, 미배포 | 배포 수행 |
| `Draft` / `Modified` | 저장만 된 상태 | 제출·배포 수행 |
| `Unknown` | 설계–런타임 데이터 불일치 | 트리거 복사 후 재배포 |

`Manage Automatic Triggers`는 선택 플랜트의 표준시로 표시됩니다. 플랜트 미선택 시 브라우저 시간이 쓰이므로 시각 비교 시 주의합니다.

---

## 5. POD Designer 설정값 상세

`POD Designer` → 대상 Order POD → Details → Material Consumption → Settings(톱니) `[확정]` 근거: `docs/sap-digital-manufacturing-pod-1/106-material-consumption.md`

| 설정 항목 | 값 | 역할 |
|---|---|---|
| `Weigh Set Zero Button Visible` | On | Weigh Material 팝업에 `Set Zero` 표시 |
| `Indicator Set Zero Scale` | Asset의 Set Zero 지표명 | 영점 명령 |
| `Weigh Set Tare Button Visible` | On | 팝업에 `Set Tare` 표시 |
| `Indicator Set Tare Scale` | Asset의 Set Tare 지표명 | Tare 모드 명령 |
| `Indicator Current Tare Weight` | Asset의 Tare 중량 지표명 | 용기 중량 표시 |
| `Indicator Current Weight` | Asset의 현재 중량 지표명 | 현재 중량 표시 |
| `Indicator Current Unit of Measure` | Asset의 UoM 지표명 | 단위 표시 |

지표명은 `Manage Asset Connectivity`에서 정의한 이름과 **문자 단위로 일치**해야 합니다. 권장 지표는 저울의 UoM과 전송 중량이며, 모드 전환용으로 Set Tare·Set Zero를 구성합니다. `[확정]`

이어서 `Configure Notifications`에서 `Weigh and Dispense Scale`을 체크합니다. 이 항목은 저울 메시지 이벤트를 구독하는 스위치입니다. `[확정]` 근거: `docs/sap-digital-manufacturing-pod-1/014-pod-notification-options.md`의 `Weigh and Dispense Scale Message`.

---

## 6. 증상별 원인 매핑

| 증상 | 우선 의심 | 확인 절 |
|---|---|---|
| `Weigh` 버튼이 아예 보이지 않음 | POD 알림 구독 미체크, Production Process 미정의, 오더 Phase 플래그 미설정 | §2 1·4번, §3-2 |
| 버튼은 보이나 회색(비활성) | 사용자 Work Center 미배정, 소비 대상 행 미선택, SFC·Phase 미시작 | §3-3, §6 하단 |
| 팝업은 뜨나 Scale 선택 목록이 비어 있음 | Resource–Work Center 배정, Asset–Resource 배정 | §3-1 6·7번 |
| Scale은 선택되나 중량이 0으로 고정 | Trigger 미활성, 지표명 불일치 | §4, §5 |
| `Set Zero`·`Set Tare`가 보이지 않음 | 해당 Visible 스위치 Off | §5 |
| 중량은 오나 단위가 비어 있음 | `Indicator Current Unit of Measure` 미매핑 | §5 |

버튼이 회색인 경우, 위 설정과 별개로 **소비 대상 컴포넌트 행이 선택되지 않았거나 해당 Phase가 시작(Start) 상태가 아니면 액션이 비활성**일 수 있습니다. `[추정]` POD에서 Phase를 Start한 뒤 컴포넌트 행을 선택한 상태에서 다시 확인하고, 이 동작은 T1-3 실측 시 함께 기록합니다.

`12` D-5 기준으로 원자재 컴포넌트는 `DISPENSE` Phase에 할당되어 있습니다. `WEIGH` Phase만 열어 놓고 컴포넌트가 없는 상태로 확인하면 소비 대상 행이 비어 있을 수 있습니다. 이 경우 `14-실측계획-0순위.md`의 칭량 Phase 계량 실측 결과에 따라 컴포넌트 할당 Phase를 조정합니다.

---

## 7. 해소되지 않을 때

1. §3의 8종과 §3-3의 4종을 모두 충족한 증적(화면 캡처)을 남깁니다.
2. `12` D-7 폴백을 적용합니다 — 수기 중량 입력으로 칭량 화면과 업무 흐름을 시연하고, 자동 중량 수신은 시연 범위에서 제외되었음을 대본에 명시합니다.
3. `07-질문지-SAP문의.md`에 다음을 추가하여 SAP에 확인합니다.
   - 대상 테넌트에서 Weigh and Dispense Scale 사용에 별도 라이선스·피처 활성화가 필요한지
   - Public Edition 연동 플랜트에서 Order-Specific Recipe의 `Weighing Relevant` 보정이 재다운로드 시 유지되는지
   - Production Connector 없이 저울 값을 수기 입력하는 경우의 표준 대체 경로
4. 결과를 `15-실측계획-1순위.md` T1-3의 결과 기록란과 `01-FitGap-종합.md` URS-062 근거란에 반영합니다.

---

## 8. 근거 문서

| 내용 | 출처 |
|---|---|
| 전제조건 8단계, `Weigh` 버튼 표시 조건, EWM 미지원 | `docs/sap-digital-manufacturing-execution/303-consuming-materials.md` |
| POD Material Consumption 저울 설정 7종 | `docs/sap-digital-manufacturing-pod-1/106-material-consumption.md` |
| `Weigh and Dispense Scale Message` 알림 옵션 | `docs/sap-digital-manufacturing-pod-1/014-pod-notification-options.md` |
| Automatic Trigger 상태 정의 | `docs/sap-digital-manufacturing-production-process-designer/047-manage-automatic-triggers.md` |
| `Weighing Relevant` 플래그와 오더 다운로드 복사 | `docs/sap-digital-manufacturing-execution/191-manage-recipes.md`, `192-phase-details.md` |
| 테넌트 Asset 현황(`INDICATOR_PY_MOCK`, `AUTO_WEIGHT_01`) | `../analysis/테넌트-실사-결과.md` §5 |
