# 설정 지시서 — ERP (SAP Cloud ERP / S/4HANA)

| 항목 | 내용 |
|---|---|
| 대상 | 사내 ERP 담당 |
| 작성일 | 2026-07-29 |
| 상태 기준일 | 2026-08-04 (칭량 실행 모델 A안 반영) |
| 목적 | 롯데바이오로직스 MES 시연에 필요한 ERP 설정과 SAP Digital Manufacturing(DM) 연동 데이터를 준비한다. |
| 업무 배경 | `02-기능프로세스-정의서.md` |
| 실행 기준 | [`10A-시연-ERP-마스터설정.md`](10A-시연-ERP-마스터설정.md) |

이 문서는 ERP 측 전제, 완료 판정, 작업 범위를 정의한다. 자재·BOM·레시피·생산버전·배치·오더의 정확한 등록값, 확인 앱, 완료 기록은 `10A-시연-ERP-마스터설정.md`를 기준으로 한다.

---

## 0. 작업 전제와 순서

### 현재 전제

| 항목 | 현재 판정 | 근거 또는 후속 조치 |
|---|---|---|
| ERP→DM 오더 연동 | 완료 | 2026-07-30 `Order Download = Completed`; 메시지 `2026073004150175702100`, 식별자 `1710/1000020` |
| `LB01` (`LOTTE BIOLOGICS - Incheon Plant 1`) 플랜트 매핑 | 완료 | 2026-07-31 ERP 자재 `B7F1/ERP001`이 `Releasable` 상태로 수신됨 |
| PP-PI 기능 | 완료 | `C201`, `COR1`, Order Type, PP-PI 활성 확인 |
| Batch Level | 완료 | ERP와 DM 모두 `Material Level` |
| `LB01` 플랜트 종속 설정 | 미완료 | 조직구조·저장위치·MRP·Process Order Type 종속값·원가·입출고 설정 필요 |

2026년 5월 실패 52건은 현재 연결 상태의 판정 근거로 사용하지 않는다. ERP 연동 장애와 `LB01` 플랜트 매핑 이슈는 종료하며, 신규 실패만 회귀 이슈로 관리한다.

### 필수 제약

| 제약 | 처리 기준 | 근거 |
|---|---|---|
| Process Order 로컬 생성 불가 | `LB01` Process Order를 ERP에서 생성하여 DM으로 배포한다. | `220-manage-orders.md`: process order는 외부 시스템에서 전송된 경우만 편집 가능 |
| 로컬 오더 Goods Receipt 불가 | 외부 SAP ERP에서 배포된 오더의 GR 경로를 사용한다. | `304-creating-goods-receipts.md` |

### 작업 우선순위

| 우선순위 | 작업 | 완료 또는 영향 |
|---|---|---|
| 완료 | E-1 연동 정상 확인 | `Order Download = Completed` |
| 완료 | E-2 PP-PI 기능 가용성 확인 | `C201`·`COR1` 사용 가능, Order Type 존재, PP-PI 활성 |
| 완료 | E-3 Batch Level 일치 확인 | ERP·DM 모두 `Material Level` |
| P0 | E-2A `LB01` 신규 플랜트 종속 설정 | 완료하지 않으면 조직·저장위치·MRP·오더유형·Work Center·원가·입출고를 사용할 수 없다. |
| P1 | E-4~E-6 마스터 정비 | 완료하지 않으면 ERP 원천의 시연 마스터를 배포할 수 없다. |
| P1 | E-8 시연 오더·배치 설정 | 완료하지 않으면 장면 1~8이 성립하지 않는다. |
| P1 | E-7 역방향 인터페이스 확인 | 완료하지 않으면 DM→ERP 실적·재고 반영을 시연할 수 없다. |
| P1 | E-9 `Capacity Scheduling Table` 설정 | 완료하지 않으면 장면 5의 일괄 순서화·배차를 시연할 수 없다. |

---

## E-1. DM 연동 정상 확인 — 완료

### 확인 결과

| 항목 | 결과 |
|---|---|
| 화면 | DM `Integration Message Dashboard` |
| 메시지 유형 | `Order Download` |
| 방향 / 상태 | `Inbound` / `Completed` |
| 메시지 번호 | `2026073004150175702100` |
| 식별자 | `1710/1000020` |
| 소스 / 타깃 | `OM82I2A` / `DMCe` |
| 처리 시각 | 2026-07-30 13:15:01 ~ 13:15:09 |
| 증적 | `analysis/evidence/2026-07-30/H-1-ERP-order-download-completed.png` |
| `LB01` 플랜트 검증 | ERP 자재 `B7F1/ERP001`, `Semifinished Product`, `Releasable` |
| `LB01` 생성 / 변경 | 2026-07-31 00:56:39 / 00:57:18 |
| `LB01` 증적 | `analysis/evidence/2026-07-31/I-1-LB01-ERP-material-B7F1.png` |

### 완료 판정

- ERP 테스트 테넌트→DM 인바운드 생산오더 경로가 정상이다.
- ERP→`LB01` 자재 수신과 플랜트 매핑이 정상이다.
- 기존 연결을 재설계하지 않고 같은 경로로 `LB01`의 추가 자재·BOM·Recipe·오더를 배포한다.

생산오더 완료 메시지의 식별자는 `1710/1000020`이고, 프로젝트 플랜트의 자재 수신 증적은 `LB01`의 `B7F1/ERP001`이다. E-4~E-8 데이터는 `LB01` 기준으로 생성한다.

---

## E-2. PP-PI 기능 가용성 확인 — 완료

### 확인 결과

롯데 시연은 Process Order 기반이다(URS-009·010). 마스터 레시피와 Process Order를 사용하려면 PP-PI(Production Planning for Process Industries)가 구성되어 있어야 한다.

| # | 확인 | 트랜잭션·경로 | 결과 |
|---|---|---|---|
| 1 | 마스터 레시피 생성 가능 여부 | `C201` (Create Master Recipe) | 가능 |
| 2 | Process Order 생성 가능 여부 | `COR1` (Create Process Order) | 가능 |
| 3 | Process Order Type 존재 | 오더유형 커스터마이징 | 존재 |
| 4 | 대상 플랜트에 PP-PI 활성 | 플랜트별 설정 | 활성 |

DM 플랜트 `1710`의 자재 `41710007`, `SG24`, `FG29`, `RM15`, `RM09`와 레시피 `41710007-1`은 구조 확인에만 사용한다. 롯데 시연 데이터는 재사용하지 않고 `LB01`로 신규 배포한다.

### 완료 판정

- PP-PI 기능 가용성 전제 4개 항목을 모두 충족했다.
- 이 판정은 신규 플랜트 `LB01`의 종속 설정 완료를 의미하지 않는다.
- E-2A를 완료한 후 E-4~E-6 마스터와 E-8 시연용 Process Order를 생성한다.
- 증적: `analysis/evidence/2026-07-31/I-2-PPPI-confirmation.md`

---

## E-2A. `LB01` 신규 플랜트 종속 설정

### 목적과 선행조건

`LB01`은 기존 `1710`의 이름을 변경한 플랜트가 아니라 신규 플랜트이다. E-4~E-8을 시작하기 전에 플랜트 종속 설정을 완료한다.

### 등록·확인 항목

| 항목 | 등록값 또는 대상 | 필수 여부 | 확인 방법 |
|---|---|---|---|
| 조직구조 | Company Code 하위 Plant, Storage Location, Purchasing Organization 관계 | 필수 | `10A` §1 `P-1~P-4` |
| MRP·PP-PI | Scope `BJ8`, Plant Parameters, MRP Controller, Production Supervisor | 필수 | `10A` §1 `P-5~P-8` |
| Process Order | `LB01`+Order Type 종속 파라미터, 원가·정산 기본값 | 필수 | `10A` §1 `P-9` |
| Work Center | Control Key, Standard Value Key, Capacity, Cost Center | 필수 | `10A` §1 `P-10` |
| 평가·입출고 | Valuation Class, 가격, Profit Center, 261/101 또는 시연 이동 전기 | 필수 | `10A` §1 `P-11` |
| 연동 회귀 | 신규 자재·BOM·레시피·Process Order 수신 상태 `Completed` | E-8 이후 필수 | `10A` §1 `P-12` |

실제 확인 앱, 구성 액티비티, 완료 기록은 [`10A-시연-ERP-마스터설정.md`](10A-시연-ERP-마스터설정.md) §1의 `P-1~P-12`를 사용한다. 공식 SAP Help의 로컬 사본과 출처는 [`SAP-Help-로컬출처.md`](../analysis/SAP-Help-로컬출처.md)에 있다.

### 완료 기준

- `10A` §1-3의 실제 할당값을 모두 기록한다.
- `P-1~P-11` 설정을 완료하고 증적을 확보한다.

`P-12`는 E-4~E-8의 산출물이 있어야 판정할 수 있으므로 E-8 완료 기준에서 확인한다.

---

## E-3. Batch Level 일치 확인 — 완료

### 환경 판정

| 항목 | 결과 |
|---|---|
| ERP 제품 | SAP Cloud ERP Public Edition |
| ERP Batch Level | `Material Level` 고정 |
| 변경 가능 여부 | 불가 |
| `OMCE` | 해당 없음 — On-Premise/Private Edition의 SAP GUI 트랜잭션 |
| DM Batch Level | `Material Level` (`AT_MATERIAL_LEVEL`) |
| ERP↔DM | 일치 |

### 판정 근거

[SAP Cloud ERP Public Edition의 Batch Management 공식 문서](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/546ac23df1254af3baca5d9afe99ed04.html)는 배치번호가 Material Level에서 고유하며 Batch Level을 구성으로 변경할 수 없다고 명시한다. Batch Level을 변경하는 On-Premise/Private Edition의 IMG/SAP GUI 트랜잭션 `OMCE`는 Public Edition에 적용하지 않는다.

[SAP DM Batch Level 문서](https://help.sap.com/docs/sap-digital-manufacturing/execution/batch-level)는 DM 값을 통합 ERP와 일치시키도록 요구한다. 현재 DM 값도 `Material Level`이므로 추가 변경은 없다.

### 완료 판정

- ERP 측 추가 설정은 없다.
- DM을 `Plant Level`로 변경하지 않는다.
- 증적: `analysis/evidence/2026-07-31/I-3-public-cloud-batch-level.md`

### 설계 영향

- 서로 다른 자재코드는 동일한 배치 문자열 `2508001`을 각각 사용할 수 있다.
- DS 배치 그룹 조회는 Batch Level 변경이 아니라 오더 `Batch` 필드와 커스텀 조회 위젯으로 구현한다.

---

## E-4. 자재마스터 정비

### 목적과 선행조건

시연용 자재 6종을 ERP 원천으로 생성해 DM에 배포한다. E-2A의 `P-1~P-11`과 `10A` §1-3의 실제 할당값을 먼저 완료한다. E-4~E-8의 상세 실행값과 완료 기록표는 [`10A-시연-ERP-마스터설정.md`](10A-시연-ERP-마스터설정.md)를 따른다.

### 시연에 필요한 자재

| 구분 | 등록값 | 필수 여부 | 설명 |
|---|---|---|---|
| 원자재 | 2종: `LTB-RM-01`, `LTB-RM-02` | 필수 | 칭량 대상 |
| 반제품 | 3종: `LTB-SF-A`, `LTB-SF-B`, `LTB-SF-C` | 필수 | 자재코드는 서로 다르게 등록하고 DS 배치 문자열은 동일하게 사용한다. |
| 제품 | 1종: `LTB-FG-D` | 필수 | 최종 입고 대상 |

자재 수량은 고정한다. 반제품 수를 변경하면 E-5의 BOM 4건, E-6의 레시피 4건, E-8의 오더 구성이 모두 달라진다.

### 필수 필드

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 배치 관리 | 활성 | 필수 | DM 다운로드 후 Batch Managed 상태를 확인한다. |
| 기본 단위(UoM) | `KG`, 소수점 셋째자리 사용 | 필수 | URS-015 시연 수량으로 확인한다. |
| Shelf Life | ERP 자재마스터에 등록 | 필수 | DM은 SLED를 계산하지 않으므로 ERP가 GR 시점에 계산해야 한다(URS-128). |
| 보관조건 | 냉장/냉동/상온 중 시연값 | 필수 | URS-135 관련 값이다. |
| 칭량 구분자 | 칭량 대상 여부 | 필수 | 표준 필드가 없으면 Classification 또는 사용자 정의 필드를 사용한다(URS-060). |
| 위험물·유해화학물질 구분자 | 원자재별 시연값 | 필수 | 칭량실 배정에 사용한다(URS-047). |

### 완료 기준

- 시연 전용 자재 6종을 생성한다.
- DM 다운로드 메시지가 `Completed`이고 자재가 `Releasable` 상태로 표시된다.

---

## E-5. BOM 정비 — 허용오차 포함

### 목적과 선행조건

투입량 과다·과소 판정(URS-093·094)과 칭량 허용오차(URS-016)에 사용할 BOM 기준수량과 컴포넌트를 등록한다. 자재 6종과 `LB01` 저장위치가 먼저 준비되어 있어야 한다. URS-063의 허용오차 초과 시 진행 차단은 표준 threshold만으로 충족되지 않으며 별도 커스텀 차단 로직이 필요하다(`01-FitGap-종합.md` §5).

`Manage BOMs`는 DM 앱이며 BOM은 DM에서 로컬 생성하거나 ERP에서 전송할 수 있다. 공식 문서에는 Phase의 threshold 편집 기능이 정의되어 있다(`191-manage-recipes.md`). 현재 테넌트에서는 필드 존재만 확인했고 컴포넌트가 있는 BOM의 입력 동작은 미검증이므로 첫 BOM 수신 후 입력 가능 여부를 확인한다. 시연의 기본 흐름은 ERP 정의→DM 전송이며, ERP 표준 화면이나 인터페이스에서 threshold를 제공하지 않고 DM 입력이 가능하면 DM에서 보정한다.

### 설정 항목

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| BOM 수 | 4건(반제품 3 + 제품 1) | 필수 | DM `Manage BOMs`에서 건수를 확인한다. |
| 반제품 컴포넌트 | BOM별 원자재 2종 | 필수 | 자재와 기준수량을 확인한다. |
| Lower Threshold | `LTB-RM-01 = −2%`, `LTB-RM-02 = −1%` | 필수 | DM Recipe Phase의 `Material Consumption`에서 확인한다. |
| Upper Threshold | `LTB-RM-01 = +2%`, `LTB-RM-02 = +1%` | 필수 | DM Recipe Phase의 `Material Consumption`에서 확인한다. |

URS-094는 컴포넌트별 허용오차 값을 다르게 등록하여 구현하며 별도 개발하지 않는다.

### 완료 기준

- BOM 4건의 DM 다운로드 메시지가 `Completed`이다.
- 반제품 BOM마다 원자재 컴포넌트 2건과 목표 허용오차 값이 표시된다.
- 첫 반제품 BOM에서 threshold 입력 동작을 확인하고 결과를 기록한다.

---

## E-6. 마스터 레시피 정비

### 목적과 선행조건

칭량 Phase가 선행하는 마스터 레시피 4건을 구성한다(A안 — 반제품 레시피 첫 Phase = 칭량). E-4 자재와 E-5 BOM, E-2A Work Center 기본 설정이 완료되어 있어야 한다.

### 등록 항목

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 레시피 수 | 4건(반제품 생산용 3 + 제품용 1) — 반제품 레시피는 칭량 Phase 포함 | 필수 | DM `Manage Routings/Recipes`에서 확인한다. |
| Phase 구성 | 공정 단계별 | 필수 | `10A` §6의 Phase 구성을 따른다. |
| `Weighing Relevant` | 반제품 레시피 3건의 칭량 Phase에 `Yes` | 필수 | 오더 다운로드 시 order-specific recipe로 복사되는지 확인한다. |
| Work Center | 칭량 Phase `LBWGH01`, 생산 Phase `LBPRD01` | 필수 | Phase 상세에서 확인한다. |
| Control Key | E-2A에서 확정한 값 | 필수 | Phase에서 선택 가능해야 한다. |

ERP 레시피 정비가 지연되면 DM에서 임시 레시피를 생성할 수 있다(`analysis/테넌트-실사-결과.md` 2-1). 다만 완료 판정은 ERP→DM 다운로드를 기본으로 한다.

### 완료 기준

- 마스터 레시피 4건의 DM 다운로드 메시지가 `Completed`이다.
- 반제품 레시피 3건의 칭량 Phase가 `Weighing Relevant = Yes`이다.

---

## E-7. 실적·재고 역방향 인터페이스

### 목적과 선행조건

DM→ERP 방향의 실적·재고 반영을 검증한다. E-1의 인바운드 완료 판정과는 별도이며, E-8의 `LB01` 리허설 오더를 배포한 후 수행한다.

### 검증 대상

| 흐름 | DM 측 트리거 | 필수 여부 | ERP 확인값 |
|---|---|---|---|
| 자재 소비(URS-098·074) | Component Consumption | 필수 | Goods Issue 반영 |
| 투입 취소 시 재고 복구(URS-099) | Component Removal | 필수 | 재고 복구 반영 |
| 실적(URS-112) | Yield Confirmation | 필수 | Quantity Confirmation 반영 |
| 제품 입고(URS-133) | Goods Receipt | 필수 | Goods Receipt 반영 |
| 자재 반납(URS-109) | Floor Stock Return | 필수 | ERP 이동예약 생성 |
| 배치번호 동기화(URS-125) | Batch 생성 | 필수 | ERP 배치 생성 또는 동기화 |

### 처리 로직

1. 입력: DM 담당과 `Manage Collaboration Links`의 directive 매핑을 확인하고 각 트리거를 실행한다.
2. 검증: 메시지 식별자, 플랜트 `LB01`, 오더, 자재, 수량을 확인한다.
3. 처리: 기본값은 `Synchronous`로 두고 ERP 전기 결과를 확인한다. 리허설 결과에 따라 흐름별 동기·비동기 값을 확정해 기록한다.
4. 실패: 메시지가 실패하면 동일 트리거의 입력값과 ERP 전기 오류를 기록하고 재처리한다. 연결 전체를 재설계하지 않는다.

`Manage Collaboration Links`는 DM 앱이므로 DM 담당과 함께 설정한다. ERP 담당의 확인 범위는 소비·실적·GR의 ERP 반영과 자재 반납의 이동유형·이동예약 생성이다. 역할 배분은 `02-기능프로세스-정의서.md` §5의 `DM 연동 구성(Destination·CPI·Collaboration Links) | ERP + BTP` 항목을 따른다.

### 완료 기준

- 6개 흐름의 아웃바운드 메시지가 각각 `Completed`로 기록된다.
- DM `Integration Message Dashboard` 캡처 6건을 확보한다.
- 자재 반납의 ERP 이동예약 생성을 확인한다.
- 흐름별 동기·비동기 선택값을 기록한다.

---

## E-8. 시연 마스터데이터·오더 설정

### 목적과 선행조건

`03-시연시나리오.md`의 8개 장면과 `12-설정지시-DM.md` D-14가 사용하는 ERP 원천 데이터를 생성한다. E-2A와 E-4~E-6을 먼저 완료한다.

1. DS 배치 `2508001`로 반제품 오더 3건과 제품 오더 1건을 묶는다. 이는 롯데 ② 배치 그룹 조회와 URS-126 배치 통일 제안의 검증 데이터이다.
2. 칭량은 별도 칭량오더 없이 반제품 레시피의 칭량 Phase로 실행한다(A안, 2026-08-04 확정 — `04-협의필요사항.md` §2). 별도 칭량 Process Order는 생성하지 않는다.

아래 코드는 시연 등록값이다. 사내 채번 체계로 대체할 수 있으나 자재코드 상이, 배치 동일, 반제품 레시피의 칭량 Phase 선행 구조는 유지한다.

`C201`과 `COR1`은 Public Edition에서 사용 가능한 경로로 확인되었다. `OMCE`는 적용하지 않으며 Batch Level은 `Material Level`로 유지한다.

### E-8-1. 자재·배치 (E-4의 시연 구체화)

| 역할 | 등록값 | 자재 유형 | 배치 | 확인 또는 사용 장면 |
|---|---|---|---|---|
| 원자재 1 | `LTB-RM-01` | Raw | `RM01-L001` | 4·5·6·7 |
| 원자재 2 | `LTB-RM-02` | Raw | `RM02-L001` | 4·5·6·7. 장면 6은 서로 다른 원자재 2종을 사용한다. |
| 반제품 A·B·C | `LTB-SF-A/B/C` | Semifinished | `2508001`(3종 모두 동일 문자열) | 1·2·7 |
| 제품 | `LTB-FG-D` | Finished | `2508001` | 1·2·8 |

- 각 자재에 배치 문자열 `2508001`의 배치 마스터를 별도로 생성한다. `Material Level`에서는 자재별로 같은 문자열을 사용할 수 있다.
- 원자재에는 칭량 구분자와 소수점 셋째자리 UoM을 등록하고, 반제품·제품에는 Shelf Life와 보관조건을 등록한다.
- 이미 수신된 `B7F1`을 반제품 1종으로 편입하여 자재 수를 줄일 수 있다.

### E-8-2. BOM (E-5의 시연 구체화)

| BOM | 컴포넌트 | 등록 허용오차 |
|---|---|---|
| 반제품 A·B·C | 원자재 1·2 (`12.500 KG` / `3.000 KG`) | 원자재 1 `−2%/+2%`, 원자재 2 `−1%/+1%` |
| 제품 D | 반제품 A·B·C | 시연 필수 아님 |

### E-8-3. 마스터 레시피 (E-6의 시연 구체화)

반제품 자재마다 생산버전 1개(`P001`)를 등록하고, 레시피 첫 Phase를 칭량으로 구성한다.

| 레시피(생산버전) | 쓰는 오더 | Phase 구성 |
|---|---|---|
| 생산용 `R-PROD-*` | 생산오더 O-1~O-3 | `0010 WEIGH`(`Weighing Relevant = Yes`, Work Center = 칭량실) → `0020 DISPENSE`(칭량용기 투입·소비) → `0030 PROCESS`(실적) |
| 제품용 `R-FG-D` | 제품오더 O-4 | 투입 → 입고 |

### E-8-4. 오더 등록값

| # | 오더 | 유형 | 헤더 자재(생산버전) | 헤더 배치 | 릴리즈 | 쓰이는 장면 |
|---|---|---|---|---|---|---|
| O-1 | 반제품 A 생산오더 | Process Order | `LTB-SF-A` (`P001`) | `2508001` | Released | 1·2·3·4·5·6·7 |
| O-2 | 반제품 B 생산오더 | Process Order | `LTB-SF-B` (`P001`) | `2508001` | Released | 1·2·3·5·6 |
| O-3 | 반제품 C 생산오더 | Process Order | `LTB-SF-C` (`P001`) | `2508001` | Released | 1·2·3·5. 상태 혼재(URS-113·114)는 DM `ExecutionStatus`로 구성한다. |
| O-4 | 제품 생산오더 | Process Order | `LTB-FG-D` (`F001`) | `2508001` | Released | 1·2·8. 수량은 용기 3개 분할 입고를 가정한다(`30.000 KG = 3 × 10.000 KG`). |

- 칭량은 O-1~O-3 레시피의 `WEIGH` Phase(Work Center `LBWGH01`)로 실행한다. 장면 5에서는 세 오더의 칭량 Phase를 일괄 순서화·배차하고, 장면 6에서는 O-1과 O-2의 칭량 Phase를 동시에 시도해 배타 차단과 예외 승인을 확인한다.
- O-3도 Release하여 배포한다. ERP `CRTD` 오더는 DM에 전송되지 않으며, 칭량 Phase 일괄 배차 3건에 O-3가 필요하다. 상태 혼재는 DM `ExecutionStatus`에서 O-1·O-2를 Active, O-3을 Not in Execution으로 구성한다.
- 헤더 배치는 오더 생성 또는 릴리즈 시 `2508001`로 확정한 후 배포한다.

배치 검증: 오더 수신 후 DM `Manage Orders`의 `Batch` 컬럼에 `2508001`이 표시되어야 한다. ERP 오더 헤더 배치의 DM `Batch` 필드 전송은 미실측 항목이다. 첫 오더 배포에서 확인하고 값이 비어 있으면 배치 지정 시점과 다운로드 설정을 조정한다.

Reservation 검증: 오더 생성 시 컴포넌트 예약(RESB)이 자동 생성되는지 확인한다. 예약의 자재와 수량이 DM 오더 상세의 Planned BOM 등에서 식별되어야 한다.

### E-8-5. 원자재 초기 재고

원자재 2종을 초도 입고(GR)하고 DM Floor Stock 수신을 확인한다. `Individual` 모드에서 용기 단위 Inventory ID로 표시되는지도 `12-설정지시-DM.md` D-2와 함께 확인한다.

### E-8-6. A안 채택으로 해소된 미결과 잔여 실측

별도 칭량오더가 소멸하여 칭량오더 헤더 자재·GR 미전기·이중입고 미결은 함께 소멸했다(2026-08-04, `04-협의필요사항.md` §2).

| 구분 | 내용 |
|---|---|
| 잔여 실측 1 | 원자재 컴포넌트는 `DISPENSE` Phase에 할당한다. `WEIGH` Phase에서 소비 전기 없이 계량·배치 분할·Inventory ID 생성이 가능한지 리허설에서 실측한다. 불가하면 컴포넌트를 `WEIGH` Phase에 할당해 소비 전기를 칭량 시점으로 이동한다(같은 오더 내 처리라 이중 전기 없음). |
| 잔여 실측 2 | 원자재 배치 분할 → 용기별 Inventory ID 생성 경로(`12` D-12·D-14) |
| 유지 원칙 | 수동 DMC 재고는 로컬 자재에만 허용된다. 비상안으로 사용할 때는 별도 로컬 시연 자재가 필요하다. 본사업에서는 칭량 결과의 ERP 실시간 반영(URS-074·098)을 소비 전기 시점과 함께 확정한다. |

### E-8-7. 검증 흐름

1. 입력: 자재·BOM·레시피·생산버전·배치와 Process Order 4건을 ERP에 등록한다.
2. 검증: 플랜트, 헤더 자재, 생산버전, 수량, 배치, Work Center, Reservation을 확인한다.
3. 처리: 오더를 릴리즈하고 정상 ERP→DM 경로로 다운로드한다.
4. 실패: `B7F1/ERP001`과 메시지 `2026073004150175702100`을 기준으로 업무 데이터 차이를 확인한다. 상태 혼재(URS-113·114)는 DM `ExecutionStatus`로 구성한다.

### 완료 기준

- 자재·배치·BOM·레시피의 DM 다운로드 상태가 `Completed`이다.
- 오더 4건(O-1~O-4)이 `Manage Orders`에 표시되고 `Batch` 컬럼이 모두 `2508001`이다.
- O-1~O-3의 칭량 Phase가 `LBWGH01`에 배정되어 있고 O-1·O-2로 배타 시연이 가능하다.
- 원자재 Floor Stock이 용기 단위로 표시된다.
- `10A` §1 `P-12`의 신규 마스터·오더 회귀검증 상태가 `Completed`이다.

---

## E-9. 캠페인 유사 운영 설정 — `Capacity Scheduling Table`

### 목적과 선행조건

롯데 ERP Campaign 객체를 별도로 만들지 않고 Cloud ERP 표준 기능으로 O-1~O-3을 한 화면에서 순서화하고 일괄 배차한다. E-8의 오더 4건이 먼저 준비되어야 한다. 상세 설정값과 조작 절차는 `10A` §3-1을 따른다. ERP는 오더 레벨 순서화를, DM `Resource Orchestration`은 칭량 Phase 배차를 담당한다(A안).

롯데 ERP의 실제 제품·버전·Campaign 기능은 미확정이다. 본사업 연동은 `06-캠페인-연동-질의대응.md`의 확인 자료를 받은 후 확정한다.

| 항목 | 등록값 | 필수 여부 | 확인 방법 |
|---|---|---|---|
| 앱 | `Capacity Scheduling Table` (`F3770`) | 필수 | 앱이 표시되고 실행되는지 확인한다. |
| 표시 대상 | O-1~O-3(레시피에 `WEIGH` Phase 포함) | 필수 | 세 오더가 한 화면에 표시되는지 확인한다. `WEIGH` Phase의 `LBWGH01` 능력 기준 표시 여부는 첫 구성에서 실측한다. |
| 생산버전 Production Line | `P001`에 지정 | 필수 | 미지정 시 해당 생산버전의 오더를 스케줄할 수 없다(`10A` §3-1). |

### 완료 기준

- O-1~O-3을 한 화면에서 선택하고 O-1→O-2→O-3 순서로 조정하여 일괄 Dispatch할 수 있다.
- 조정한 예정시각이 DM `Resource Orchestration` Worklist에 반영된다(`12` D-6A).

---

## 완료 체크리스트

| # | 작업 | 완료 | 비고 |
|---|---|---|---|
| E-1 | DM 연동 정상 확인 (`Order Download` + `LB01` ERP 자재) | 완료 | 기존 연결 유지 |
| E-2 | PP-PI 기능 가용성 확인 (`C201`·`COR1`·Order Type·플랜트 활성) | 완료 | 기능 가용성 확인 종료 |
| E-2A | `LB01` 신규 플랜트 종속 설정 (`10A` §1 `P-1~P-12`) | 미완료 | `P-1~P-11`은 E-4 이전, `P-12`는 E-8 이후 검증 |
| E-3 | Public Edition Batch Level 일치 확인 | 완료 | ERP·DM 모두 `Material Level` |
| E-4 | 자재마스터 6종(배치관리·Shelf Life 포함) | 미완료 | `10A` 완료 기록표에 증적 등록 |
| E-5 | BOM 4건 + 허용오차 값 | 미완료 | `10A` 완료 기록표에 증적 등록 |
| E-6 | 마스터 레시피·생산버전 4건 + 칭량 Phase `Weighing Relevant` | 미완료 | `10A` 완료 기록표에 증적 등록 |
| E-7 | 역방향 인터페이스 확인 | 미완료 | E-8 리허설 오더로 판정 |
| E-8 | 시연 오더 4건(O-1~O-4) + 배치 `2508001` + Reservation | 미완료 | E-4~E-6 이후 수행. 장면 1~8의 공통 선행조건 |
| E-9 | `F3770`에서 O-1~O-3 일괄 Dispatch·순서 조정 | 미완료 | E-8 이후 수행. 장면 5와 연계 |

---

## 실패 시 확인

| 상황 | 대응 |
|---|---|
| `LB01` 메시지가 새로 실패 | 정상 메시지 `2026073004150175702100`과 자재 `B7F1/ERP001`을 기준으로 업무 데이터 차이를 확인하고 신규 회귀 이슈로 기록한다. |
