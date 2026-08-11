# 시연 ERP 마스터 설정서

| 항목 | 내용 |
|---|---|
| 대상 | ERP 마스터데이터·PP-PI 담당 |
| ERP | SAP Cloud ERP Public Edition |
| 프로젝트 플랜트 | `LB01` (`LOTTE BIOLOGICS - Incheon Plant 1`) |
| 최초 작성일 | 2026-07-31 |
| 기준일 | 2026-08-04(칭량 실행 모델 A안 — 생산오더 내 칭량 Phase 반영) |
| 목적 | 롯데바이오 SAP DM 시연에 필요한 ERP 마스터와 트랜잭션 데이터를 생성하고 검증한다. |

이 문서는 [`10-설정지시-ERP.md`](10-설정지시-ERP.md)의 E-4~E-8을 실행 가능한 마스터 구축표로 통합한 문서다. 시연 흐름은 [`03-시연시나리오.md`](03-시연시나리오.md), DM 측 후속 설정은 [`12-설정지시-DM.md`](12-설정지시-DM.md)를 따른다.

---

## 0. 목적과 구축 순서

`LB01`은 완전 신규 플랜트이므로 플랜트 생성 후 조직구조, 저장위치, MRP, Process Order Type 종속 파라미터, Work Center 기본 설정, 원가·입출고 설정을 추가해야 한다. 공통 코드는 신규 생성하지 않고 기존 값을 `LB01`에 할당한다.

현재 증적은 ERP 연동과 기능 가용성만 입증한다. `LB01` 플랜트 종속 설정은 아래 두 단계로 완료한다.

1. 신규 플랜트 사전 설정 — §1의 `P-1~P-12`
2. 시연 마스터·트랜잭션 구축 — §3~§10

### 완료된 환경 전제

| 항목 | 현재 판정 | 근거 또는 후속 조치 |
|---|---|---|
| ERP→DM 오더 연동 | 완료 | 메시지 `2026073004150175702100`; 연결 경로 정상 |
| `LB01` 플랜트 매핑 | 완료 | `B7F1/ERP001` 수신; ERP↔DM 플랜트 코드 정상 |
| 마스터 레시피 기능 | 사용 가능 | `LB01`용 레시피는 별도 생성한다. |
| Process Order 기능 | 사용 가능 | `LB01` 종속 설정은 §1에서 확인한다. |
| Process Order Type | 코드 존재, 할당 미확인 | `LB01` 종속 파라미터를 확인한다. |
| `LB01` PP-PI | 활성, 상세 설정 미확인 | MRP·원가·Control Key 등을 §1에 기록한다. |
| Batch Level | 완료 | ERP·DM 모두 `Material Level`; 별도 설정 없음 |

완료 판정은 `LB01` 마스터 생성, Process Order 저장, GI/GR 테스트까지 통과한 경우에만 적용한다. `C201`과 `COR1`의 실행 가능 여부는 기능 가용성 근거로만 사용한다.

### 새로 구축할 최소 수량

| 구분 | 수량 | 내용 |
|---|---:|---|
| 신규 플랜트 설정 확인 | 12항목 | 조직·저장위치·MRP·PP-PI·원가·입출고·연동 |
| Work Center/Resource | 3 | 칭량실 2곳 + 생산실 1곳 |
| 자재 | 6 | 원자재 2 + 반제품 3 + 제품 1 |
| BOM | 4 | 반제품 3 + 제품 1 |
| 마스터 레시피 | 4 | 반제품 생산용 3(칭량 Phase 포함) + 제품용 1 |
| 생산버전 | 4 | 각 레시피와 BOM을 연결 |
| 배치 | 6 | 원자재 배치 2 + 공통 문자열 `2508001`을 자재별 4개 |
| 초기 재고 | 2 | 원자재 2종 |
| Process Order | 4 | 생산오더 4(반제품 3 + 제품 1). 별도 칭량오더 없음(A안) |

### 생성 순서

```text
LB01 조직구조·플랜트 설정 확인
  → 기존 공통 코드 재사용 / LB01 신규 할당
  → Work Center/Resource
  → 자재마스터
  → BOM
  → 마스터 레시피
  → 생산버전
  → 배치·초기 재고
  → Process Order·Reservation
  → DM 다운로드·검증
```

생산버전은 자재, BOM, 레시피가 모두 준비된 후 생성한다.

---

## 1. `LB01` 신규 플랜트 사전 설정과 확인 경로

### 1-1. 처리 원칙

| 처리 구분 | 대상 | 확인 기준 |
|---|---|---|
| 신규 생성 | `LB01` 조직단위, 저장위치, `LB01`용 Work Center와 마스터 | 코드와 유효기간을 완료 기록표에 남긴다. |
| 기존값 재사용 후 `LB01` 할당 | Order Type, Control Key, 평가·원가 코드 등 공통 설정 | `LB01`에 실제 할당되었는지 확인한다. |
| 기존값 재사용 | 자재유형, UoM, 구매그룹 등 플랜트 비종속·공통 코드 | 실제 사용값을 §1-3에 기록한다. |
| 확인만 수행 | Public Edition 고정 Batch Level, 검증된 ERP↔DM 연결 | 값을 변경하지 않는다. |

SAP Cloud ERP Public Edition의 조직구조는 SAP Central Business Configuration의 [`Configure Your Organizational Structure`](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/1ee4c4d35d7d486785ddcb368eeb7c73.html)에서 확인한다. 여기서 Plant를 Company Code 아래에 만들고 Storage Location 및 필요한 조직 관계를 추가한다.

이 문서에서 사용하는 공식 SAP Help의 로컬 사본, 원문 URL, 다운로드 시각, 재생성 방법은 [`SAP-Help-로컬출처.md`](../analysis/SAP-Help-로컬출처.md)에 기록되어 있다.

제품별 구성은 다음 중 현재 랜드스케이프가 제공하는 경로를 사용한다.

- 3-System Landscape: `SAP Central Business Configuration` → `Business Processes Configuration` → 구성 액티비티 검색
- 기존 구성 환경: `Manage Your Solution` (`F1241`) → `Configure Your Solution` → 구성 액티비티 검색

### 1-2. 신규 플랜트 설정 체크리스트

| # | 확인 항목 | 처리 | 확인·설정 경로 | 완료 기준 | 상태 |
|---|---|---|---|---|---|
| P-1 | Plant `LB01`와 Company Code 관계 | 신규/할당 | CBC → `Configure Your Organizational Structure`(앱 표시명 `Organizational Structure`) → Company Code 아래 Plant | `LB01`이 올바른 Company Code 하위에 있고 Confirm·Deploy 완료 | 미완료 |
| P-2 | Storage Location | 신규 | CBC → `Configure Your Organizational Structure` → `LB01` → Storage Location | 원자재·반제품·제품용 저장위치가 생성·배포됨 | 미완료 |
| P-3 | Purchasing Organization 관계 | 할당 | CBC → `Configure Your Organizational Structure` → `LB01` Relations | 원자재 외부조달 시 표준 구매조직이 연결됨 | 미완료 |
| P-4 | Plant 기본정보 | 신규/확인 | CBC 조직구조의 `LB01` 상세 + 구성 환경에서 `plant` 검색 | 주소·국가·공장달력·시간대가 시연 환경과 일치 | 미완료 |
| P-5 | Process Manufacturing Scope | 확인 | CBC → `Define Scope` → `BJ8` 검색 | `Make-to-Stock – Process Manufacturing Based on Process Order (BJ8)` 활성·배포 | 미완료 |
| P-6 | MRP 플랜트 파라미터 | 신규/복사 | 구성 환경 → `Define Plant Parameters Overview`, `Check MRP Types`, `Check Lot-Sizing Procedures` | `LB01` 항목이 있고 사용할 MRP Type·Lot Size를 선택할 수 있음 | 미완료 |
| P-7 | MRP Controller | 신규/할당 | 구성 환경 → `Define MRP Controllers`; Fiori `My Area of Responsibility` (`F4796`) | `LB01`+MRP Controller 조합이 있고 담당자에게 할당됨 | 미완료 |
| P-8 | Production Supervisor | 신규/할당 | `Manage Product Master Data` → Plant → MRP/Work Scheduling의 값 도움말 | `LB01` 자재에서 선택 가능하고 담당자 책임영역에 표시됨 | 미완료 |
| P-9 | Process Order Type 종속 파라미터 | 할당 | 구성 환경 → `Define Order-Type-Dependent Parameters for Process Orders` (`102810`) | `LB01`+Order Type 행이 있고 구현·원가·정산 기본값이 유효함 | 미완료 |
| P-10 | Control Key·Work Center 기본값 | 재사용/할당 | 구성 환경 → `Define Control Key`, `Define Standard Value Key`, `Determine Person Responsible`, `Define Capacity Category`, `Define Task List Usage for Work Centers` | 레시피 Phase에서 선택 가능하고 확인·자재이동·원가 기능이 일치함 | 미완료 |
| P-11 | 평가·원가·입출고 | 할당/실행확인 | Product Master의 Accounting/Costing + `102810` Cost Accounting + `Post Goods Movement` (`MIGO`) | 제품 표준가격·평가클래스가 유효하고 Process Order 저장 및 261/101 또는 시연 이동 전기가 가능함 | 미완료 |
| P-12 | ERP→DM `LB01` 배포 | 부분 확인 | DM `Integration Message Dashboard` + Manage Materials | `B7F1/ERP001` 수신 완료; 신규 마스터·오더도 같은 경로에서 `Completed` 확인 | 부분 완료 |

P-12의 기존 자재 수신은 조직·연동의 최소 조건만 증명한다. P-1~P-11은 별도로 완료한다.

### 1-3. 재사용 코드와 `LB01` 할당값

아래 표의 실제 사용값을 채우기 전에는 시연 마스터를 생성하지 않는다.

| 항목 | 등록 방식 | 필수 여부 | 실제 등록값 | 확인 방법 | 상태 |
|---|---|---|---|---|---|
| Process Order Type | 기존값을 `LB01`에 할당 | 필수 | 미확정 — 확인 후 입력 | 구성 액티비티 `102810` + `COR1` 값 도움말 | 미완료 |
| 원자재 자재유형 | 기존값 재사용 | 필수 | 미확정 — 확인 후 입력 | `Manage Product Master Data` (`F1602`) → Create/Copy | 미완료 |
| 반제품 자재유형 | 기존값 재사용 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Create/Copy | 미완료 |
| 제품 자재유형 | 기존값 재사용 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Create/Copy | 미완료 |
| MRP Controller | `LB01` 신규/할당 | 필수 | 미확정 — 확인 후 입력 | `Define MRP Controllers` + `F4796` | 미완료 |
| Production Supervisor | `LB01` 신규/할당 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Plant → MRP/Work Scheduling 값 도움말 | 미완료 |
| Control Key | 기존값을 레시피에 사용 | 필수 | 미확정 — 확인 후 입력 | `Define Control Key` + `Manage Master Recipes` Phase | 미완료 |
| 원자재 저장위치 | `LB01` 신규 | 필수 | 미확정 — 확인 후 입력 | CBC 조직구조 → `LB01` Storage Location | 미완료 |
| 반제품 저장위치 | `LB01` 신규 | 필수 | 미확정 — 확인 후 입력 | CBC 조직구조 → `LB01` Storage Location | 미완료 |
| 제품 저장위치 | `LB01` 신규 | 필수 | 미확정 — 확인 후 입력 | CBC 조직구조 → `LB01` Storage Location | 미완료 |
| 구매그룹 | 기존값 재사용 | 조건부 | 미확정 — 확인 후 입력 | `F1602` → Purchasing | 미완료 |
| 평가클래스 | 자재유형에서 허용된 기존값 사용 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Accounting | 미완료 |
| 가격결정·표준가격 | 자재별 신규값 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Accounting/Costing | 미완료 |
| Profit Center | 기존값을 `LB01` 자재에 할당 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Plant/Accounting | 미완료 |
| Cost Center | 기존값을 Work Center에 연결 | 필수 | 미확정 — 확인 후 입력 | `Manage Work Centers` → Costing | 미완료 |
| 보관조건 | 기존값 재사용 | 필수 | 미확정 — 확인 후 입력 | `F1602` → Plant/Storage | 미완료 |

### 1-4. 마스터·트랜잭션 확인 앱

| 대상 | SAP Cloud ERP Public Edition 확인 경로 | 확인할 값 |
|---|---|---|
| 조직구조·저장위치 | CBC [`Configure Your Organizational Structure`](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/1ee4c4d35d7d486785ddcb368eeb7c73.html)(앱 표시명 `Organizational Structure`) | `LB01`의 상위 Company Code, Storage Location, Relations, Confirm/Deploy |
| 자재 | [`Manage Product Master Data` (`F1602`)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/0483875792f25c08e10000000a441470.html) | Plant `LB01`, MRP·Work Scheduling·Accounting·Storage·Batch 필드 |
| Work Center | [`Manage Work Centers`](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/6f957d2464b746c4b6485b49051dbab4.html) | Plant, Category, Usage, Standard Value Key, Control Key, Capacity, Cost Center |
| BOM | [`Maintain Bill of Material` (`F1813`; 테넌트가 Version 2를 제공하면 `F1813A`)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/82cc8757c483ad6be10000000a4450e5.html) | Plant `LB01`, BOM Usage `1`, Alternative `01`, 컴포넌트·수량·유효기간 |
| 마스터 레시피 | [`Manage Master Recipes`](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/044193180a83415f93949c9939015206.html) | Plant, Group/Counter, Status, 제품 할당, Operation/Phase, Work Center |
| 생산버전 | `Manage Production Versions - C223` | Material+Plant, Version, BOM Usage/Alternative, Recipe Group/Counter, 유효기간·Lot Size |
| 배치 | [`Manage Batches` (`F2462`)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/34b021588aee0a02e10000000a44147b.html) 또는 `Create Batch` (`MSC1N`) | Material, Plant, Batch, 상태, 제조일, SLED |
| 초기 재고·이동 | [`Post Goods Movement` (`MIGO`)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/38b1ba53422bb54ce10000000a174cb4.html) + `Stock - Single Material` (`F1076`) | `LB01` 저장위치, Batch, Unrestricted 수량, Material Document |
| Process Order | [`Process Order`](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/788d91d41b294b1bb21d914c68aa3d71.html) + `Create Process Order` (`COR1`) | Material, Plant `LB01`, Order Type, 생산버전, 수량, Phase, Control Key, 저장위치 |
| ERP→DM 결과 | DM `Integration Message Dashboard` | Message Type, `Completed`, 식별자, Payload의 Plant·Material·Order |

앱 검색 결과가 없으면 기능 부재로 판정하기 전에 사용자 역할을 확인한다. 구성은 Configuration Expert, 자재는 Product Master Specialist, BOM은 BOM/Production Engineer, 레시피·오더는 Production Engineer/Supervisor - Process Manufacturing 권한이 필요하다.

코드가 비어 있으면 시연 마스터를 먼저 만들지 않는다. 기존 플랜트 설정은 참조 원본으로만 사용하고, 복사한 값이 `LB01`에 실제 할당됐는지 위 경로에서 다시 확인한다.

---

## 2. 시연 공통 설계값

아래 값은 시연 장면을 성립시키는 고정 등록값이다.

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| Plant | `LB01` | 필수 | 프로젝트 전용 플랜트 |
| 기본 UoM | `KG` | 필수 | 소수점 셋째자리 칭량 시연에 사용한다. |
| Batch Management | 모든 자재 `Yes` | 필수 | 배치 조회·투입·입고에 필요하다. |
| Batch Level | `Material Level` | 필수 | Public Edition 고정값이며 DM과 일치해야 한다. |
| 공통 DS 배치 | `2508001` | 필수 | 반제품 3종과 제품 1종의 그룹 조회에 사용한다. |
| 반제품 수 | 3종 | 필수 | 공정 순서 일괄 조회의 고정 수량이다. |
| 제품 수 | 1종 | 필수 | 최종 입고와 용기 분할에 사용한다. |
| 칭량 실행 구조 | 생산오더 내 칭량 Phase | 필수 | 반제품 레시피 첫 Phase `0010 WEIGH`를 `LBWGH01`에 배정한다(A안, 2026-08-04 확정). 별도 칭량오더 없음 |
| 생산버전 | 반제품별 1개 | 필수 | 생산용 `P001`을 사용한다(칭량용 `W001` 소멸). |
| 칭량 Phase Work Center | `LBWGH01` | 필수 | O-1·O-2의 칭량 Phase를 같은 Work Center에 배정해 동시 칭량 배타를 확인한다. |
| Cloud 캠페인 유사 운영 | O-1~O-3 일괄 선택·순서화·배차 | 필수 | ERP `Capacity Scheduling Table`과 DM `Resource Orchestration`에서 확인한다. |
| 제품 GR | DM에서 수동 수행 | 필수 | 장면 8에서 용기 3개 입고를 확인한다. |
| Inventory ID | `2508001001`~`2508001003` | 필수 | DM 재고 ID이며 ERP 배치가 아니다. |

`B7F1/ERP001`은 연동 확인용 증적으로 유지한다. 시간 절약을 위해 반제품으로 편입할 수는 있지만, 기본안은 아래 `LTB-*` 6종을 새로 만들어 시연 데이터와 검증 증적을 명확히 분리하는 것이다.

---

## 3. Work Center / Resource 마스터

### 목적과 선행조건

칭량·생산 Phase에 배정할 Work Center 3곳을 등록한다. §1의 Control Key, Capacity, Cost Center 관련 값을 먼저 확정한다. PP-PI 테넌트 용어에 따라 Work Center 또는 Resource 앱을 사용한다.

### 등록값

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 칭량실 1 | `LBWGH01` / Lotte Weighing Room 1 | 필수 | `LB01`, 사용 가능, 유효 Cost Center·Control Key·Capacity. O-1~O-3 레시피의 칭량 Phase에 배정한다. |
| 칭량실 2 | `LBWGH02` / Lotte Weighing Room 2 | 필수 | `LB01`, 사용 가능, `LBWGH01`과 같은 기본 설정. 대체 칭량실 시연에 사용한다. |
| 생산실 | `LBPRD01` / Lotte Production Room 1 | 필수 | `LB01`, 사용 가능, 생산용 Capacity. 반제품·제품 생산 Phase에 배정한다. |

### 확인 및 완료 기준

- 유효기간이 리허설·시연일을 포함한다.
- Phase에서 선택 가능하다.
- 원가계산이 필수인 테넌트라면 Cost Center·Activity Type을 유효하게 연결한다.
- `LBWGH01`과 `LBWGH02`는 별도 코드로 만든다.
- 저울 `Resource`와 Asset Connectivity 설정은 DM 측 작업이다. ERP에 저울 Asset을 중복 생성하지 않는다.
- 세 Work Center가 `LB01`에 유효 상태로 등록되고 해당 Phase에서 선택 가능하면 완료한다.

---

### 3-1. Capacity Scheduling Table — 여러 생산오더 통합 관리

#### 목적과 선행조건

롯데 ERP Campaign 객체를 별도로 만들지 않고 Cloud ERP 표준 기능으로 O-1~O-3을 한 화면에서 순서화하고 일괄 배차한다. Work Center, 생산버전 `P001`, 오더 O-1~O-3이 먼저 준비되어야 한다.

ERP는 오더 레벨의 중기 계획과 최초 순서를 정하고, DM은 칭량 Phase 단위의 현장 배차와 진행 모니터링을 담당한다(A안 역할 분담). DM에서 변경한 일정은 `12-설정지시-DM.md` D-6A의 `Backward Update`로 ERP에 반영하는 구성을 우선한다.

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 앱 | `Capacity Scheduling Table` (`F3770`) | 필수 | 앱을 실행할 수 있어야 한다. |
| Area of Responsibility | `LB01` + 담당 MRP Controller 또는 Work Center Group | 필수 | 세 오더가 대상 범위에 표시되는지 확인한다. |
| Industry Type | `Process` | 필수 | Process Order 기준으로 조회한다. |
| 표시 대상 | O-1~O-3(레시피에 `WEIGH` Phase 포함) | 필수 | 세 오더가 한 화면에 표시되어야 한다. `WEIGH` Phase의 `LBWGH01` 능력 기준 표시 여부는 첫 구성에서 실측한다. |
| 생산버전 Production Line | `P001`의 `Production Line` 지정(권고 `LBPRD01`) | 필수 | 미지정 시 해당 생산버전의 오더를 스케줄할 수 없다(`docs/sap-s4hana-cloud-production-planning-and-control/348-prerequisites-for-capacity-scheduling-table.md`). |
| Planning Mode | Sequence 우선 | 필수 | Sequence 테이블에서 순서를 변경한다. |
| Scheduling Strategy | Finite/Find Slot 우선, 환경 제약 시 Infinite | 필수 | 선택값을 완료 기록에 남긴다. |

#### 확인 절차

1. O-1~O-3을 동시에 선택한다.
2. 일괄 Dispatch한다.
3. Sequence 테이블에서 O-1 → O-2 → O-3 순서로 조정한다.
4. 저장 후 오더별 예정시각을 확인한다.
5. DM 오더 갱신·Resource Orchestration Worklist(칭량 Phase) 반영 여부를 확인한다.
6. DM에서 순서를 바꾼 경우 변경 일정이 ERP에 역반영되는지 확인한다.

#### 완료 기준

- O-1~O-3을 한 화면에서 선택하고 순서를 조정하여 일괄 Dispatch할 수 있다.
- ERP 변경값이 DM에 반영된다.
- `Backward Update`를 구성한 경우 DM 변경 일정도 ERP에 반영된다.

롯데 ERP/Private Campaign 연동 질의는 시연 데이터에 Campaign ID를 추가하지 않고 `06-캠페인-연동-질의대응.md`로 대응한다.

---

## 4. 자재마스터

### 목적과 선행조건

시연용 자재 6종을 생성하고 배치·MRP·원가·수명·분류 값을 등록한다. §1-3의 플랜트 종속 실제 값과 §3의 Work Center를 먼저 확정한다.

### 4-1. 생성 대상

| 등록값 | 설명 | 역할·조달 | 기본 배치 | 필수 여부 | 확인 방법 |
|---|---|---|---|---|---|
| `LTB-RM-01` | Lotte Raw Material 01 | 원자재 1·외부조달 | `RM01-L001` | 필수 | 시연 장면 4·5·6·7 |
| `LTB-RM-02` | Lotte Raw Material 02 | 원자재 2·외부조달 | `RM02-L001` | 필수 | 시연 장면 4·5·6·7 |
| `LTB-SF-A` | Lotte Semifinished A | 공정 반제품 A·내부생산 | `2508001` | 필수 | 시연 장면 1·2·7 |
| `LTB-SF-B` | Lotte Semifinished B | 공정 반제품 B·내부생산 | `2508001` | 필수 | 시연 장면 1·2 |
| `LTB-SF-C` | Lotte Semifinished C | 공정 반제품 C·내부생산 | `2508001` | 필수 | 시연 장면 1·2 |
| `LTB-FG-D` | Lotte Finished Product D | 최종 제품·내부생산 | `2508001` | 필수 | 시연 장면 1·2·8 |

### 4-2. 전 자재 공통 필드

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| Plant | `LB01` | 필수 | 모든 자재의 Plant 뷰에서 확인한다. |
| Base Unit of Measure | `KG` | 필수 | 소수점 셋째자리 수량 입력을 확인한다. |
| 상태 | Released/Active | 필수 | 생성·BOM·오더·입출고가 가능해야 한다. |
| Batch Management | `Yes` | 필수 | 모든 자재에 적용한다. |
| Batch Level | `Material Level` | 확인 | Public Edition 고정값이므로 변경하지 않는다. |
| MRP Type | `LB01`에서 Process Order를 생성할 수 있는 유효값 | 필수 | §1-3의 실제 값을 기록한다. |
| Lot-Size Procedure | 개별/정적 로트 중 테넌트 유효값 | 필수 | §1-3의 실제 값을 기록한다. |
| MRP Controller | §1-3에서 확정한 코드 | 필수 | Plant 뷰에서 선택 가능한지 확인한다. |
| Production Supervisor | §1-3에서 확정한 코드 | 필수 | Plant 뷰에서 선택 가능한지 확인한다. |
| Valuation Class | 자재유형에 허용된 값 | 필수 | Accounting 뷰에서 확인한다. |
| Price Control / Price | 입출고·Process Order 원가계산이 가능한 값 | 필수 | GI/GR 테스트로 확인한다. |
| Profit Center | §1-3에서 확정한 코드 | 필수 | Plant/Accounting 뷰에서 확인한다. |
| Storage Location | 역할별 §1-3 코드 | 필수 | 원자재·반제품·제품 위치를 구분한다. |
| Period Indicator | `D`(일) | 권고 | 고객 또는 사내 표준값이 있으면 해당 값을 사용한다. |
| Total Shelf Life | `365`일 | 필수 | 고객 또는 사내 표준값이 있으면 대체한다. |
| Minimum Remaining Shelf Life | `30`일 | 필수 | 고객 또는 사내 표준값이 있으면 대체한다. |
| Weighing Indicator | 원자재 `Yes`, 그 외 `No` | 필수 | 표준 필드가 없으면 Classification/Custom Field를 사용한다. |
| Hazardous/Chemical Indicator | 원자재별 시연값 | 필수 | 표준 필드가 없으면 Classification/Custom Field를 사용한다. |

고객 또는 사내 표준 수명값이 있으면 `365/30` 대신 해당 값을 사용한다. Total Shelf Life와 Minimum Remaining Shelf Life는 비워 두지 않는다. DM은 SLED를 계산하지 않고 ERP GR 결과를 동기화하므로 장면 8 전에 ERP 수명값이 필요하다.

### 4-3. 역할별 차이

| 설정 | 원자재 `LTB-RM-*` | 반제품 `LTB-SF-*` | 제품 `LTB-FG-D` |
|---|---|---|---|
| 자재유형 | Raw Material 계열 | Semifinished 계열 | Finished Product 계열 |
| Procurement Type | External (`F` 계열) | In-house (`E` 계열) | In-house (`E` 계열) |
| 생산버전 | 없음 | `P001` | `F001` |
| BOM | 컴포넌트이므로 없음 | BOM 01 | BOM 01 |
| Backflush | `No` 권고 | 해당 없음 | 해당 없음 |
| Auto GR | 해당 없음 | `No` | `No` — DM GR 시연 |
| 저장위치 | 원자재/Floor Stock 연동 위치 | 반제품 위치 | 제품 GR 위치 |

`KG` 수량은 `12.500`, `3.000`처럼 소수점 셋째자리까지 입력해 URS-015를 확인한다.

### 4-4. 확인 및 완료 기준

- 자재 6종이 `LB01`에 Released/Active 상태로 등록된다.
- 모든 자재의 Batch Management가 `Yes`이고 기본 UoM이 `KG`이다.
- DM `Manage Materials`에 6종이 `Releasable` 상태로 표시되고 다운로드 메시지가 `Completed`이다.

---

## 5. BOM 마스터

### 목적과 선행조건

반제품 BOM 3건과 제품 BOM 1건을 생성한다. §4의 자재 6종과 역할별 저장위치가 먼저 준비되어야 한다.

### 5-1. 공통 설정

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| Plant | `LB01` | 필수 | BOM 헤더에서 확인한다. |
| BOM Usage | Production | 필수 | 생산용 BOM으로 등록한다. |
| Alternative BOM | `01` | 필수 | 생산버전 연결값과 일치해야 한다. |
| Status | Released/Active | 필수 | 오더 생성 시 선택 가능해야 한다. |
| Valid From | 리허설일 이전 | 필수 | 리허설·시연일을 포함해야 한다. |
| Base UoM | `KG` | 필수 | 자재 기본 UoM과 일치해야 한다. |

### 5-2. BOM 구조

| 헤더 자재 | 기준수량 | 컴포넌트 | 수량 | DM 목표 허용오차 |
|---|---:|---|---:|---|
| `LTB-SF-A` | `15.500 KG` | `LTB-RM-01` | `12.500 KG` | Lower `−2%` / Upper `+2%` |
| `LTB-SF-A` | `15.500 KG` | `LTB-RM-02` | `3.000 KG` | Lower `−1%` / Upper `+1%` |
| `LTB-SF-B` | `15.500 KG` | `LTB-RM-01` | `12.500 KG` | Lower `−2%` / Upper `+2%` |
| `LTB-SF-B` | `15.500 KG` | `LTB-RM-02` | `3.000 KG` | Lower `−1%` / Upper `+1%` |
| `LTB-SF-C` | `15.500 KG` | `LTB-RM-01` | `12.500 KG` | Lower `−2%` / Upper `+2%` |
| `LTB-SF-C` | `15.500 KG` | `LTB-RM-02` | `3.000 KG` | Lower `−1%` / Upper `+1%` |
| `LTB-FG-D` | `30.000 KG` | `LTB-SF-A` | `10.000 KG` | 시연 필수 아님 |
| `LTB-FG-D` | `30.000 KG` | `LTB-SF-B` | `10.000 KG` | 시연 필수 아님 |
| `LTB-FG-D` | `30.000 KG` | `LTB-SF-C` | `10.000 KG` | 시연 필수 아님 |

허용오차는 최종적으로 DM Recipe Phase의 `Material Consumption`에서 위 값으로 보여야 한다. 현재 테넌트에서는 threshold 필드 존재만 확인했고 컴포넌트가 있는 BOM의 입력 동작은 미검증이다. Public Edition ERP 표준 BOM 화면이나 인터페이스가 Lower/Upper Threshold를 직접 제공하지 않으면 다음 순서로 확인한다.

1. ERP BOM에는 기준수량과 컴포넌트를 정확히 만든다.
2. BOM 다운로드 후 DM에서 Phase별 Lower/Upper Threshold 입력 컨트롤이 활성화되는지 확인한다.
3. 입력이 가능하면 목표값을 등록하고, 입력이 불가능하면 지원 경로 재확인 항목으로 기록한다.
4. ERP 담당 완료표에는 `DM 후속 설정 필요`와 확인 결과를 표시한다.

ERP에 없는 필드를 다른 BOM 필드로 대체하지 않는다.

### 5-3. 검증 흐름과 완료 기준

1. 입력: §5-1과 §5-2의 헤더, 기준수량, 컴포넌트, 수량을 등록한다.
2. 검증: BOM Usage, Alternative `01`, 유효기간, 컴포넌트 수량을 확인한다.
3. 처리: BOM 4건을 DM으로 다운로드한다.
4. 예외: Lower/Upper Threshold가 전송되지 않으면 DM 입력 가능 여부를 확인한다. 입력이 가능하면 보정하고, 불가능하면 완료 처리하지 않고 지원 경로를 재확인한다.

BOM 4건이 DM `Manage BOMs`에 표시되고 헤더·컴포넌트·기준수량이 일치하며, 첫 반제품 BOM의 threshold 입력 동작과 결과를 기록하면 완료한다.

---

## 6. 마스터 레시피와 생산버전

### 목적과 선행조건

반제품 생산용 3건(칭량 Phase 포함)과 제품용 1건의 레시피·생산버전을 생성한다(A안 — 별도 칭량용 레시피 없음). §3 Work Center, §4 자재, §5 BOM을 먼저 완료한다.

### 6-1. 공통 레시피 설정

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| Plant | `LB01` | 필수 | 레시피 헤더에서 확인한다. |
| 상태 | Released/Active | 필수 | 오더 생성 시 선택 가능해야 한다. |
| Validity | 리허설·시연일 포함 | 필수 | 유효 시작·종료일을 확인한다. |
| Base Quantity | 해당 BOM 기준수량과 동일 | 필수 | BOM 기준수량과 대조한다. |
| Control Key | §1에서 확정한 PP-PI 유효값 | 필수 | Phase에서 선택 가능해야 한다. |
| BOM Assignment | 해당 자재 BOM `01` | 필수 | 생산버전 연결값과 일치해야 한다. |
| Production Version | §6-2 표의 값 | 필수 | 자재·BOM·레시피 연결을 확인한다. |

### 6-2. 생성 대상 4건

| 헤더 자재 | 생산버전 | 레시피 | Phase | Work Center | `Weighing Relevant` | Auto GR |
|---|---|---|---|---|---|---|
| `LTB-SF-A` | `P001` | `R-PROD-A` | `0010 WEIGH` → `0020 DISPENSE` → `0030 PROCESS` | `WEIGH`=`LBWGH01`, 나머지=`LBPRD01` | `WEIGH`만 Yes | No |
| `LTB-SF-B` | `P001` | `R-PROD-B` | `0010 WEIGH` → `0020 DISPENSE` → `0030 PROCESS` | `WEIGH`=`LBWGH01`, 나머지=`LBPRD01` | `WEIGH`만 Yes | No |
| `LTB-SF-C` | `P001` | `R-PROD-C` | `0010 WEIGH` → `0020 DISPENSE` → `0030 PROCESS` | `WEIGH`=`LBWGH01`, 나머지=`LBPRD01` | `WEIGH`만 Yes | No |
| `LTB-FG-D` | `F001` | `R-FG-D` | `0010 CHARGE` → `0020 COMPLETE` | `LBPRD01` | No | No |

### 6-3. Phase별 확인

| Phase | 필수 확인 |
|---|---|
| `WEIGH` | `Weighing Relevant = Yes`, `LBWGH01` 배정, 칭량 화면 활성. 원자재 컴포넌트는 `DISPENSE`에 할당하므로, 컴포넌트 없이 계량·분할이 가능한지 리허설 실측(불가 시 컴포넌트를 `WEIGH`로 이동 — 소비 전기가 칭량 시점이 됨) |
| `DISPENSE` | 원자재 컴포넌트(BOM) 할당 — Planned BOM/Material Consumption으로 식별, 소비 전기 시점 |
| `PROCESS` | 실적확정 가능, 생산 Work Center 배정 |
| `CHARGE` | 반제품 A·B·C 투입 가능 |
| `COMPLETE` | 제품 실적 후 DM Goods Receipt가 가능하도록 Auto GR `No` |

`Weighing Relevant`가 ERP Public Edition 화면에서 직접 제공되지 않더라도 DM에 다운로드된 Order-Specific Recipe에서 `Yes`가 되는 것이 합격 기준이다. 필요하면 DM에서 보정하고 ERP 레시피·인터페이스에서 값이 유실되는지 첫 다운로드 때 기록한다.

### 6-4. 생산버전 확인

- `P001`은 반제품 생산오더 O-1~O-3에서만 선택한다.
- `F001`은 제품 오더 O-4에서만 선택한다.
- 생산버전의 유효기간과 Lot Size 범위가 시연 오더 수량을 포함한다.
- 생산버전이 정확한 BOM `01`과 레시피를 가리키는지 확인한다.
- `P001`의 Production Line을 지정한다(권고 `LBPRD01`). 미지정 시 `Capacity Scheduling Table`(§3-1)에서 해당 생산버전의 오더를 스케줄할 수 없다(`docs/sap-s4hana-cloud-production-planning-and-control/348-prerequisites-for-capacity-scheduling-table.md`).

### 6-5. 확인 및 완료 기준

- 레시피와 생산버전 4건의 자재·BOM·Phase·Work Center 연결이 일치한다.
- 반제품 레시피 3건의 `WEIGH` Phase가 DM에서 `Weighing Relevant = Yes`로 표시된다.
- `P001`, `F001`의 유효기간과 Lot Size가 해당 오더 수량을 포함한다.

---

## 7. 배치 마스터와 초기 재고

### 목적과 선행조건

원자재 칭량 재고와 반제품·제품 공통 배치 문자열을 준비한다. §4 자재와 §1-3 저장위치를 먼저 완료한다. Public Edition의 Batch Level은 `Material Level` 고정이므로 `2508001`은 자재별 별도 배치로 등록한다.

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| `LTB-RM-01` 배치·재고 | `RM01-L001`, `100.000 KG` | 필수 | 배치를 생성하고 Unrestricted Stock을 확인한다. |
| `LTB-RM-02` 배치·재고 | `RM02-L001`, `100.000 KG` | 필수 | 배치를 생성하고 Unrestricted Stock을 확인한다. |
| `LTB-SF-A` 배치 | `2508001`, 초기 수량 `0` | 필수 | 사전 생성하거나 오더/GR 시 자동 생성할 수 있어야 한다. |
| `LTB-SF-B` 배치 | `2508001`, 초기 수량 `0` | 필수 | 사전 생성하거나 오더/GR 시 자동 생성할 수 있어야 한다. |
| `LTB-SF-C` 배치 | `2508001`, 초기 수량 `0` | 필수 | 사전 생성하거나 오더/GR 시 자동 생성할 수 있어야 한다. |
| `LTB-FG-D` 배치 | `2508001`, 초기 수량 `0` | 필수 | 사전 생성하거나 오더/GR 시 자동 생성할 수 있어야 한다. |

원자재 재고 조건:

- Plant `LB01`
- §1에서 정한 원자재 저장위치
- 사용 가능한 Unrestricted Stock
- 생산일·SLED 입력
- DM Floor Stock으로 내려오는 연동 대상
- 두 원자재 모두 오더 3건과 리허설 재수행을 감당할 수량 확보

`2508001001`, `2508001002`, `2508001003`은 ERP 배치번호가 아니라, 장면 8에서 같은 ERP 배치 `2508001`을 가진 제품 용기 3개를 구분하는 DM Inventory ID이다.

### 확인 및 완료 기준

- 원자재 2종에 배치와 `100.000 KG`의 Unrestricted Stock이 표시된다.
- 반제품 3종과 제품 1종에 배치 문자열 `2508001`을 사용할 수 있다.
- 원자재 재고가 DM Floor Stock에 수신되고 메시지가 `Completed`이다.

---

## 8. 시연용 Process Order — 마스터 완료 후 생성

### 목적과 선행조건

시연 장면에서 사용할 생산오더 4건을 생성한다(A안 — 별도 칭량오더 없음). §1~§7의 플랜트 설정과 마스터가 완료되어 있어야 한다.

| ID | 설명 | 헤더 자재 | 생산버전 | 계획수량 | 헤더 배치 | 상태 | Work Center |
|---|---|---|---|---:|---|---|---|
| O-1 | 반제품 A 생산 | `LTB-SF-A` | `P001` | `15.500 KG` | `2508001` | Released | 칭량 Phase `LBWGH01` / 생산 Phase `LBPRD01` |
| O-2 | 반제품 B 생산 | `LTB-SF-B` | `P001` | `15.500 KG` | `2508001` | Released | 칭량 Phase `LBWGH01` / 생산 Phase `LBPRD01` |
| O-3 | 반제품 C 생산 | `LTB-SF-C` | `P001` | `15.500 KG` | `2508001` | Released(상태 혼재는 DM `ExecutionStatus`로 구성) | 칭량 Phase `LBWGH01` / 생산 Phase `LBPRD01` |
| O-4 | 제품 D 생산 | `LTB-FG-D` | `F001` | `30.000 KG` | `2508001` | Released | `LBPRD01` |

### 입력·검증·처리 흐름

1. 입력: §1에서 확정한 Process Order Type과 §8 표의 자재, 생산버전, 수량, 배치, Work Center를 입력한다.
2. 검증: BOM 컴포넌트 Reservation이 자동 생성되고 자재·수량·저장위치가 채워졌는지 확인한다.
3. 처리: 헤더 배치 `2508001`을 확정하고 O-1~O-4를 Release한다. 실제 오더번호를 완료표에 기록한다.
4. 실패·예외: ERP `CRTD` 오더는 DM에 전송되지 않고 `REL` 시점에 전송되므로([How Order Statuses Change in a Business Scenario](https://help.sap.com/docs/sap-digital-manufacturing/execution/how-order-statuses-change-in-business-scenario)) O-3도 Release하여 배포한다 — 칭량 Phase 일괄 배차 3건(장면 5)에 필요하다. 상태 혼재(URS-113·114)는 DM `ExecutionStatus`에서 O-1·O-2를 Active, O-3을 Not in Execution으로 구성한다.

### 칭량 실행 잔여 실측 — A안

별도 칭량오더가 소멸하여 칭량오더 헤더 자재·GR 미전기·이중입고 미결은 함께 소멸했다(2026-08-04, `04-협의필요사항.md` §2). GR은 생산오더에서만 전기한다.

| 항목 | 내용 |
|---|---|
| 칭량 Phase 계량 동작 | 원자재 컴포넌트는 `DISPENSE` Phase에 할당한다. `WEIGH` Phase에서 소비 전기 없이 계량·배치 분할·Inventory ID 생성이 가능한지 리허설에서 실측한다. 불가하면 컴포넌트를 `WEIGH` Phase에 할당해 소비 전기를 칭량 시점으로 이동한다(같은 오더 내 처리라 이중 전기 없음). |
| 용기 재고 생성 | 칭량 결과 용기의 재고 생성은 DM 측 지원 경로로 검증한다. ERP에서 수신한 자재는 수동 DMC 재고 생성 대상으로 가정하지 않는다. [SAP DM Floor Stock 필드 문서](../../../docs/sap-digital-manufacturing-execution/247-fields-51c8abb8053643488884e67f038c9599.md)는 수동 DMC 재고를 로컬 자재에만 허용한다. 비상안으로 DMC 재고를 사용할 때는 별도 로컬 시연 자재가 필요하다. |
| ERP 담당 범위 | O-1~O-4의 BOM과 Reservation까지 보장하고, 실제 GI·용기재고·소비 정합은 리허설에서 확인한다. 본사업에서는 칭량 결과의 ERP 반영(URS-074·098)을 소비 전기 시점과 함께 확정한다. |

---

## 9. ERP → DM 배포와 검증 순서

| 순서 | 배포 대상 | DM 확인 화면·값 | 합격 기준 |
|---:|---|---|---|
| 1 | 자재 6종 | Manage Materials | `LB01`, 6종, `Releasable`, Batch Managed |
| 2 | BOM 4건 | Manage BOMs | 헤더·컴포넌트·기준수량 일치 |
| 3 | 레시피 4건 | Manage Recipes | Phase·Work Center·BOM 연결 |
| 4 | 칭량 Phase | Phase Details | 반제품 레시피 3건의 `WEIGH` Phase `Weighing Relevant = Yes` |
| 5 | 허용오차 | Material Consumption | RM1 `±2%`, RM2 `±1%` |
| 6 | 원자재 배치·재고 | Manage Floor Stocks | 원자재 2종과 사용가능 수량 표시 |
| 7 | Process Order 4건 | Manage Orders | 헤더 자재·상태·`Batch = 2508001` |
| 8 | Reservation | Order 상세 Planned BOM | 자재·수량·저장위치 식별 |

모든 인터페이스 메시지는 `Completed`여야 한다. 실패 시 다음 순서로 확인한다.

1. 정상 기준 자재 `B7F1/ERP001`과 필수 필드를 비교한다.
2. 정상 기준 오더 메시지 `2026073004150175702100`과 업무 데이터 차이를 비교한다.
3. 실패한 마스터 종류와 식별자를 별도 회귀 이슈로 기록한다.

### 첫 오더 미실측 항목

1. ERP Process Order의 헤더 배치 `2508001`이 DM `Order.Batch`로 내려오는가.
2. ERP Reservation 정보가 DM Planned BOM/Order 상세에서 시연 가능한 형태로 식별되는가.

둘 중 하나라도 비어 있으면 커스텀 위젯 개발 전에 배치 지정 시점과 오더 다운로드 매핑을 먼저 보정한다.

---

## 10. 완료 기록표

### `LB01` 신규 플랜트 사전 설정

| # | 대상 | 목표 | 실제 값·증적 | 완료 |
|---|---|---:|---|---|
| P-A | 조직구조·저장위치 | P-1~P-4 | 작업 후 입력 | 미완료 |
| P-B | PP-PI·MRP | P-5~P-8 | 작업 후 입력 | 미완료 |
| P-C | Process Order·Work Center·원가 | P-9~P-11 | 작업 후 입력 | 미완료 |
| P-D | ERP→DM 신규 데이터 회귀검증 | P-12 | `B7F1/ERP001` 수신 완료, 신규 데이터 미확인 | 부분 완료 |

### 마스터

| # | 대상 | 목표 | 실제 ID·버전 | ERP 완료 | DM 확인 |
|---|---|---:|---|---|---|
| M-1 | Work Center/Resource | 3 | 작업 후 입력 | 미완료 | 미완료 |
| M-2 | 자재 | 6 | 작업 후 입력 | 미완료 | 미완료 |
| M-3 | BOM | 4 | 작업 후 입력 | 미완료 | 미완료 |
| M-4 | 마스터 레시피 | 4 | 작업 후 입력 | 미완료 | 미완료 |
| M-5 | 생산버전 | 4 | 작업 후 입력 | 미완료 | 미완료 |
| M-6 | 배치 | 6 | 작업 후 입력 | 미완료 | 미완료 |
| M-7 | 원자재 초기 재고 | 2 | 작업 후 입력 | 미완료 | 미완료 |

### 시연 트랜잭션

| # | 대상 | 목표 | 실제 오더번호 | ERP 완료 | DM 확인 |
|---|---|---:|---|---|---|
| T-1 | 반제품 생산오더 O-1~O-3 | 3 | 작업 후 입력 | 미완료 | 미완료 |
| T-2 | 제품 생산오더 O-4 | 1 | 작업 후 입력 | 미완료 | 미완료 |
| T-3 | 칭량 Phase 배차 준비 | O-1~O-3의 `WEIGH` Phase가 `LBWGH01`에 배정 | 작업 후 입력 | 미완료 | 미완료 |
| T-4 | Reservation | 오더별 자동 생성 | 작업 후 입력 | 미완료 | 미완료 |
| T-5 | 헤더 Batch | 전 오더 `2508001` | 작업 후 입력 | 미완료 | 미완료 |
| T-6 | Capacity Scheduling | O-1~O-3 일괄 Dispatch·순서 O-1→O-2→O-3 | 작업 후 입력 | 미완료 | 미완료 |

### 최종 완료 조건

- [ ] §1의 `P-1~P-11`을 실제 값·증적으로 완료했고, `P-12` 신규 데이터 회귀검증이 `Completed`다.
- [ ] §1-3의 `LB01` 생성·재사용·할당값 표가 모두 채워졌다.
- [ ] ERP 마스터 수량이 `3 / 6 / 4 / 4 / 4 / 6 / 2`와 일치한다.
- [ ] 자재·BOM·레시피 다운로드가 모두 `Completed`다.
- [ ] 반제품 레시피 3건의 칭량 Phase가 `Weighing Relevant = Yes`다.
- [ ] 원자재별 허용오차 `±2%`, `±1%`가 DM에 보인다.
- [ ] Process Order 4건이 DM에 표시된다(O-3도 Release·배포). 상태 혼재 연출은 DM `ExecutionStatus`로 구성했음을 기록한다.
- [ ] 전 오더의 DM `Batch` 컬럼이 `2508001`이다.
- [ ] O-1·O-2의 칭량 Phase가 같은 `LBWGH01`에 배정됐다.
- [ ] Capacity Scheduling Table에서 O-1~O-3을 일괄 Dispatch하고 순서를 변경할 수 있다.
- [ ] O-1~O-4 Reservation이 DM에서 식별된다.
- [ ] 제품 오더 O-4가 `30.000 KG`·헤더 배치 `2508001`·Auto GR `No`로 DM에 배포됐다(용기 3개 Inventory ID `2508001001`~`003` 분할 입고 확인은 `12` D-12·D-14 소관).

---

## 11. ERP 범위가 아닌 항목

아래는 시연에 필요하지만 이 문서의 ERP 마스터 생성 대상이 아니다.

| 항목 | 담당 문서 |
|---|---|
| DM Business Settings·`Individual` 재고 모드 | [`12-설정지시-DM.md`](12-설정지시-DM.md) D-2 |
| DM Lower/Upper Threshold 보정 | `12` D-4·D-5 |
| DM Work Center/Resource 표시·저울 Asset | `12` D-6·D-7 |
| POD·전자서명·라벨·체크리스트 | `12` D-8~D-13 |
| Inventory ID `2508001001`~`003` | `12` D-12·D-14 |
| ERP 연동 자재의 칭량 용기 재고 생성 | `12` D-14에서 지원 경로 검증. 수동 DMC 재고는 로컬 자재만 가능 |
| 배치/자재 그룹 조회 위젯 | [`13-구현지시-DM확장.md`](13-구현지시-DM확장.md) |
