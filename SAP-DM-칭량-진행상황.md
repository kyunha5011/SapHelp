# SAP DM 칭량(Weigh & Dispense) 구축 — 진행 상황

> 최종 갱신: 2026-08-11 (세션 1)
> 작성 목적: 다음 세션에서 이어서 작업하기 위한 인수인계

---

## 1. 목표

SAP Digital Manufacturing의 **Order POD → Material Consumption 플러그인**에서 **칭량(Weigh & Dispense)** 을 수행한다.

- 현장 **중량계(OPC UA 통신)** 를 DM에 연결하여 실시간 중량을 POD 화면에 반영
- 칭량으로 자재를 분배하고, **동일 배치 내 inventory ID를 `배치번호 + seq` 형태로 관리**

### 핵심 발견 (세션 1)

**칭량은 SAP DM 표준 기능이다. 커스텀 개발 불필요.**
Material Consumption 플러그인에 **`Weigh and Dispense Scale`** 기능이 내장되어 있으며,
`Weigh` 버튼 → `Weigh Material` 팝업에서 `Set Zero` / `Set Tare` / `Add Weight`(분할 계량) / `Confirm` 을 제공한다.

**OPC UA는 Cloud Connector로 직접 연결하지 않는다.**
```
[중량계 설비] --OPC UA--> [Production Connector] --HTTPS--> [Cloud Connector] --> [SAP DM]
                          (현장 Windows 서버)         ↑
                                          Access Control에 매핑할 내부 호스트는
                                          "Production Connector"이지 중량계가 아님
```
> 출처: `Production Connectivity Model.pdf` p.21
> "클라우드 → Production Connector 통신은 Cloud Connector를 경유. Production Connector → 클라우드는 직접(Cloud Connector 없이)."

Production Connector(on Windows)가 지원하는 shop floor system 타입:
`OPC UA Server`, `IP21 Server`, `OPC DA Server`, `OPC HDA Server`, `Asset Framework Server`

---

## 2. 환경 정보

### SAP DM (execution)
| 항목 | 값 |
|---|---|
| 테넌트 | `cloud-platform-integration-partner-p300005-qhzagpq9.execution.us20-quality.web.dmc.cloud.sap` |
| 환경 | **us20-quality** (파트너 데모 / 검증 환경) |
| Plant | **`LB01`** (LOTTE BIOLOGICS - Incheon Plant 1) |
| 사용자 | kyunha.kim@dongkuk.com |

### SAP S/4HANA Cloud (Public Edition)
| 항목 | 값 |
|---|---|
| 테넌트 | `my438158.s4hana.cloud.sap` |
| 클라이언트 | Partner Demo Customizing **GVA/100** |
| 플랜트명 | DM의 `LB01`과 **동일함을 확인 완료** ✅ |

### SAP BTP
| 항목 | 값 |
|---|---|
| Subaccount ID | `2c35db18-36d5-40fc-ba6c-f1dbb83921b3` |
| Subaccount 이름 | `cloud-platform-integration-partner-p300005-qhzagpq9` |
| Region | **us20** = US West (WA) - Azure |
| Region Host | `cf.us20.hana.ondemand.com` |
| 역할 할당 완료 | `Cloud Connector Administrator`, `Connectivity and Destination Administrator` |

### Cloud Connector (로컬 PC)
| 항목 | 값 |
|---|---|
| 관리 UI | `https://localhost:8443` (Administrator) |
| 연결 상태 | **Connected** (2026-08-10 23:30:25 부터) ✅ |
| **Location ID** | **`msiPC`** ← DM의 Cloud Connector 오브젝트에 동일하게 입력해야 함 |
| Description | MSI PC |
| Auto Renewal | Off |
| Managed | No |
| Access Control | **미설정** (Cloud to On-Premises 비어 있음) |

> 연결 시 `Region: UNKNOWN` 으로 표시되는 것은 정상이다.
> authentication.data 파일 내부에 `"region":"UNKNOWN"` 으로 들어 있으며 표시용 라벨일 뿐이다.
> ⚠️ authentication.data는 **유효시간이 3분 내외**다. 다운로드 즉시 적용할 것.

---

## 3. 확정된 사실 (검증 완료)

### ✅ EWM 미통합 — 3중 확인 완료

`Weigh and Dispense Scale` 은 **EWM 통합 시스템에서 미지원**이므로 이것이 최대 관문이었으나, 통과했다.
> 출처: `05. Manufacturing Execution.pdf` p.90

| 확인 항목 | 결과 |
|---|---|
| `Manage Collaboration Links` → `EWM_COLLABORATION_SHOPORDER_RELEASE` | **Directives: No data** (미활성) |
| `Manage Business Settings` → Integration → `EWM Destination` | **비어 있음** |
| `Integration Mode` = `S/4HANA Cloud` | `EWM Destination` 필드 자체가 **`S/4HANA` 모드 전용** → EWM 통합 경로 없음 |

> 목록에 EWM 링크 16개가 보이는 것은 **카탈로그**일 뿐이며, 활성 여부는 각 링크의 **Directives** 매핑으로 판단한다.

### ✅ Plant / Recipe 설정 — 칭량에 적합

| 앱 | 설정 | 값 | 평가 |
|---|---|---|---|
| `Manage Plants` | Manufacturing Terminology | **Process** | ✅ Recipe/Phase 구조 |
| `Manage Plants` | Time Zone / Local | Asia/Seoul / YES | 정상 |
| `Edit Recipe` → Phase `0011` | Description | **WEIGH** | 칭량 페이즈 존재 |
| 〃 | **`Weighing Relevant`** | **YES** | ✅ 전제조건 8번 완료 |
| 〃 | Work Center | **`LBWGH01`** | 칭량 워크센터 |
| 〃 | Operation Activity Master | `50000001-1-0011` | |
| 〃 | Base Qty / Control Key | 15.500 KG / YBP4 | |
| 〃 | **`Production Process`** | **비어 있음** | ⬜ 나중에 production process 생성 후 연결할 자리 |

> `Weighing Relevant`: "SAP ERP, S/4HANA, S/4HANA Cloud에서 전송된 **오더별 라우팅은 모두 칭량 대상으로 자동 정의**된다."
> 출처: `04. Manufacturing Master Data Management.pdf` p.22

### ✅ Inventory 설정 (`Manage Business Settings` → Inventory)

| 설정 | 값 | 평가 |
|---|---|---|
| **`Inventory Management`** | **YES** | ✅ 최중요. ERP/EWM 완전 재고 통합 활성 → **inventory ID가 생성됨** (No였으면 배치+seq 요구사항 원천 불가) |
| **`Inventory Management Mode`** | **Individual** | ✅ 개별 재고 레코드 관리 |
| `Send Event Upon Stock Change` | NO | ⚠️ 재고 변동 이벤트 미발송 |
| **`Third-Party Inventory Management`** | **NO** | ⚠️ `/inventories` API로 **DMC origin 재고만** 생성 가능. ERP/EWM origin 생성 불가 |
| `Allow Updating Third-Party Inventories` | NO (잠김) | 위 설정에 종속 |
| `Display Data Fields` | **Batch Number, Storage Location** | ✅ POD에 배치/저장위치 노출 |
| `Batch Level` | `Batch unique at material level` | 배치가 자재 단위로 유일 |

### ✅ S/4HANA 연동 설정 (`Manage Business Settings` → Integration)

| 필드 | 값 | 평가 |
|---|---|---|
| `Integration Mode` | **S/4HANA Cloud** | = S/4HANA Cloud Public Edition |
| `ERP Time Zone` / `Language` | Asia/Seoul / English - E | ✅ |
| `ERP Destination` / `EWM Destination` / `ERP Logical System` | 모두 공란 | ✅ **정상** — 셋 다 `S/4HANA` 모드 전용 필드 |

> "SAP S/4HANA Cloud Public Edition 시스템의 경우 **`ERP Time Zone` 과 `Language` 만 입력**하면 된다."
> 출처: `06. Technical Configuration and Integration.pdf` p.63

---

## 4. 미해결 이슈

### 🔴 이슈 1 — `Manage Integration Workflows` 앱 오류 (원인 특정 완료)

**증상:** `INVCON02`, `INVCON03` 둘 다 열 때 동일 에러
```
http status 500 INTERNAL_SERVER_ERROR
Could not extract response: no suitable HttpMessageConverter found
for response type [class java.lang.Object] and content type [text/html]
```

**원인:** **`CPI_DESTINATION_TMN` Destination 누락 또는 오구성**
> "`CPI_DESTINATION_TMN` destination은 **`Manage Integration Workflows` 앱의 전제조건**이며,
> `Integration Message Dashboard`의 `Fetch CPI Logs` 기능에도 필요하다."
> 출처: `Technical_Business_Custom.pdf` p.58, p.62

이 앱은 워크플로 정의를 DM이 아니라 **SAP Cloud Integration(CPI) 테넌트 관리 노드(TMN)** 에서 읽어온다.
JSON 대신 `text/html`(로그인/에러 페이지)이 반환되어 파싱에 실패하는 것.

**해결 절차:**

1. BTP Cockpit → 해당 서브어카운트 → `Connectivity` → `Destinations` 에서 `CPI_DESTINATION_TMN` 확인/생성

   | 필드 | 값 |
   |---|---|
   | Name | `CPI_DESTINATION_TMN` (철자 정확히) |
   | Type | `HTTP` |
   | Proxy Type | `Internet` |
   | URL | SAP Cloud Integration **management URL** (iFlow 런타임 URL 아님) |
   | Authentication | `BasicAuthentication` |
   | User / Password | **P-user** / 비밀번호 |
   | Use Default Client Trust Store | 체크 유지 |

2. CPI 서브어카운트에서 P-user에 역할 부여 (Destination만 만들면 안 됨):
   `ESBMessaging.send`, `AuthGroup.BusinessExpert`, `AuthGroup.Administrator`, `AuthGroup.IntegrationDeveloper`

3. 검증: Destination의 `Check Connection` 또는 DM `Integration Message Dashboard` → `Check Integration Configuration`

> 별도로 `CPI_DESTINATION_IFLMAP` 이라는 다른 destination도 존재하므로 혼동 주의.

### 🔴 이슈 2 — S/4HANA ↔ DM 데이터 파이프 미개통 의심

- `Manage Storage Locations` **0건** (Plant LB01)
- 저장위치는 **독립 복제 대상이 아님**. ERP에서 전송되는 **자재(material)/오더(order)에 저장위치 데이터가 실려 있으면 DM이 자동 생성**한다.
  수동 생성도 가능하나 **양쪽 코드가 동일해야** 매핑된다.
  이 두 경로로 만들어진 저장위치는 DM이 **ERP-managed 또는 local** 로 간주 (EWM-managed 아님).
  > 출처: `04. Manufacturing Master Data Management.pdf` p.65

- 이슈 1과 합쳐 보면 **"DM 쪽 스위치는 켜졌으나 CPI 파이프가 아직 안 뚫린 상태"** 로 추정됨.
- **확인 방법:** `Integration Message Dashboard` 앱 → 메시지가 아예 없으면 미개통 / `Failed`가 쌓였으면 개통 후 오류

### 🟡 이슈 3 — Inventory ID = `배치 + seq` 구현 방안 미확정

**표준 넘버링 패턴으로는 불가능하다.** `Manage Next Numbers` 의 `Inventory Receipt` 타입에서 쓸 수 있는 치환 파라미터에 **배치가 없다.**

사용 가능한 전체 목록:
```
{PLANT}  {MATERIAL_NAME}  {MATERIAL_VERSION}
{DATE_TIME[timepattern]}  {ISO_DATE_TIME[timepattern]}
{ONEDIGITYEAR}  {ISO_ONEDIGITYEAR}
{WEEKOFYEAR}  {TWODIGIT_WEEKOFYEAR}  {ISO_WEEKOFYEAR}  {ISO_TWODIGIT_WEEKOFYEAR}
+ Prefix / Suffix 고정문자, Sequence Length, Number Base, Increment By
```

**검토했으나 불가로 판명된 것:**
- ❌ `{ORDER_NAME}` / `{PRIORITY}` 를 ERP에서 배치번호와 동일하게 만들어 우회 → **`SFC Release`, `SFC Serialize`, `SFC Relabel` 에서만 동작**. `Inventory Receipt`에서 사용 불가 (`03. Manufacturing Configuration.pdf` p.27)
- ❌ `{SFC}` → `SFC Serialize` / `Relabel` 전용
- ❌ `{MATERIAL_GROUP}` → `SFC Release` 전용
- ❌ `{WORK_CENTER}` → `Packing Unit / Handling Unit` 전용
- ❌ Next Number **Extension** (SAP Note 3142639) → 전달 파라미터가 `PLANT, MATERIAL_NAME, MATERIAL_VERSION, MATERIAL_GROUP, PRIORITY, ORDER_NAME, ORDER_TYPE, SFC` 뿐이며 **배치가 없음**
- ❌ `Manage Floor Stocks` 수동 입력 → **`Material Origin = LOCAL`** 자재만 가능. S/4에서 내려온 원자재는 ERP origin

**남은 방안:**

| 안 | 방법 | 조건 |
|---|---|---|
| **A (정공법)** | **`INVCON03` Custom XSLT** — `Manage Integration Workflows`에서 지정. 인바운드 IDoc 페이로드에 **배치번호가 포함**되므로 XSLT로 배치+seq 조합 가능 | **이슈 1 해결 선행 필수** |
| **B (유력 대안)** | 칭량 후 **`/inventories`, `/inventories/bulkCreate` API**로 소분 재고 생성 시 **inventory ID 직접 지정** | `Third-Party Inventory Management: NO` 때문에 **DMC origin만** 가능. ERP origin 필요 시 스위치 변경 |

> **참고 (Inventory ID 생성 규칙, `05. Manufacturing Execution.pdf` p.43):**
> - ERP에서 재고 전송 → `Inventory Receipt` 패턴 (또는 INVCON03 Custom XSLT)
> - POD에서 SFC 생산 완료 → **inventory ID = SFC와 동일**
> - Order POD 입고 플러그인 → `Inventory Receipt` 패턴
> - `Manage Floor Stocks` 입고 → 수동 지정 가능, 미지정 시 `Inventory Receipt` 패턴

### ❓ 열린 질문 (업무 확인 필요)

1. **`배치+seq` 문자열이 하드 요구사항인가?**
   Individual 모드 + `Display Data Fields`에 `Batch Number`가 이미 포함되어 **각 재고 레코드가 배치를 독립 필드로 보유**한다.
   즉 **배치 기준 추적성(genealogy)은 ID 형식과 무관하게 이미 확보**된다.
   - YES (GMP 라벨/문서 규정, 기존 시스템 I/F) → A 또는 B안 필수
   - NO (배치 추적이 목적) → 표준 패턴으로 충분, 커스텀 개발 불필요

2. **"칭량해서 분배"의 정확한 의미는?**
   - (a) BOM 컴포넌트를 계량해서 **소비(goods issue) 전기** → 표준 `Weigh and Dispense Scale` 범위 내
   - (b) 계량 결과로 **소분 재고를 새로 생성** → 표준 범위 밖. `Manage Floor Stocks` 또는 API 기반 별도 설계 필요

3. **중량계 설비가 자체 OPC UA 서버를 갖고 있는가?**
   아니면 Python(`asyncua`) 래퍼가 필요한가?

---

## 5. 작업 트랙 (3개 병렬 진행 가능)

### 🟢 트랙 A — 저울 연결 (마스터데이터 준비 완료, 바로 착수 가능)

**`Weigh and Dispense Scale` 활성화 전제조건 8단계** (출처: `05. Manufacturing Execution.pdf` p.89)

| # | 항목 | 앱 | 상태 |
|---|---|---|---|
| 8 | 해당 phase에 `Weighing Relevant` = Yes | `Manage Routings/Recipes` | ✅ **완료** (Phase 0011 WEIGH) |
| — | Plant = Process 산업 | `Manage Plants` | ✅ **완료** |
| — | EWM 미통합 | — | ✅ **확정** |
| — | `Inventory Management` = YES | `Manage Business Settings` | ✅ **완료** |
| — | `COLLABORATION_GOODS_ISSUE_CONFIRMATION` → `GOODS_ISSUE_CONFIRMATION` 매핑 | `Manage Collaboration Links` | ⬜ **미확인** |
| — | 작업자에게 work center 할당 | `Manage User Assignments` | ⬜ |
| 0 | 중량계를 OPC UA로 노출 (설비 자체 또는 Python 래퍼) | — | ⬜ |
| 2a | **Production Connector 설치** (현장 Windows 서버)<br>main service 포트, 서버 인증서(**CN = FQDN 일치**), Location ID = `msiPC` | — | ⬜ |
| 2b | **Cloud Connector Access Control 설정** | Cloud Connector UI | ⬜ |
| 2c | DM에 Cloud Connector 오브젝트 생성 (Location ID = `msiPC`) | `Configure Production Connectivity` | ⬜ |
| 2d | DM에 Production Connector 오브젝트 생성 | 〃 | ⬜ |
| 2e | Shop floor system 생성 (타입 `OPC UA Server`) | 〃 | ⬜ |
| 3 | 저울 Asset 생성 + Indicator 매핑 | `Manage Asset Connectivity` | ⬜ |
| 1 | production process 정의 + **`Weigh and Dispense Scale Read`** 서비스 소비 | `Production Process Designer` | ⬜ |
| 4 | Indicator 변경 시 production process 호출하는 subscription | `Manage Automatic Triggers` | ⬜ |
| 6 | 저울 resource를 work center `LBWGH01`에 할당 | `Manage Work Centers` | ⬜ |
| 7 | 저울 Asset ID를 resource에 할당 | `Manage Resources` | ⬜ |
| 5a | Material Consumption 플러그인 Settings에서 indicator 7종 설정 | `POD Designer` | ⬜ |
| 5b | `Configure Notifications` → **`Weigh and Dispense Scale` 체크** | 〃 | ⬜ |

#### 저울이 노출해야 할 OPC UA 태그 5종 ↔ POD Designer 설정 매핑

| OPC UA 노드 | POD Designer 설정 항목 | 방향 |
|---|---|---|
| 현재 중량 | `Indicator Current Weight` | 읽기 |
| 현재 단위 | `Indicator Current Unit of Measure` | 읽기 |
| 현재 용기 중량 | `Indicator Current Tare Weight` | 읽기 |
| 영점 명령 | `Indicator Set Zero Scale` | 쓰기 |
| 용기중량 설정 명령 | `Indicator Set Tare Scale` | 쓰기 |

\+ 버튼 표시 스위치 2개: `Weigh Set Zero Button Visible`, `Weigh Set Tare Button Visible`

#### Cloud Connector Access Control 설정값 (2b)

`Cloud to On-Premises` → `ACCESS CONTROL` → `Add System Mapping`

| 항목 | 값 |
|---|---|
| Back-End Type | **`Non-SAP System`** (또는 `Other SAP System`) |
| Protocol | **HTTPS** |
| Internal Host / Port | Production Connector cloud integration server의 **FQDN : main service 포트** |
| Virtual Host / Port | 임의 이름 (예: `prodconn-msipc:443`) → DM의 `Virtual Host URL`에 동일 입력 |
| Resources | Production Connector 노출 경로 + **`Path and all sub-paths`** |

> ⚠️ System Mapping만 만들고 **Resources를 등록하지 않으면 모든 요청이 차단**된다. 가장 흔한 실수.
> ⚠️ 저장 시 내부 호스트로 `/` 에 HEAD 요청 ping이 발생 → `Reachable` 확인 가능.

#### DM Production Connector 오브젝트 필드 (2d)

`Configure Production Connectivity` → `Production Connectors` → Create
(출처: `Production Connectivity Model.pdf` p.29~30)

- `Internal Host` = `https://<FQDN>:<port>` — **FQDN이 서버 인증서의 CN과 정확히 일치해야 함**
- `Plant` = LB01
- `Connections` → 위에서 만든 Cloud Connector 선택
- `Virtual Host URL` = Cloud Connector에서 정한 가상 호스트
- `Test Connection` 으로 검증
- `Company Name` = 생성될 인증서의 조직명
- Cloud Connector 설정 전이면 `Define Later` 선택 가능

> 필요 역할: **`Automation_Engineer`** (연결 오브젝트 생성), **`Production_Operator`** (POD 실행)
> ⚠️ Production Connector는 **하나의 DM 테넌트에만** 연결된다.
> ⚠️ Production Connector 설치 가이드 / `Pre-configurations and Configurations` 챕터는 **현재 보유 PDF에 없음** — 별도 확보 필요.

### 🔴 트랙 B — S/4HANA ↔ DM 통합 (막힘)

이슈 1 + 이슈 2. `CPI_DESTINATION_TMN` 부터 시작.
파트너 데모/Quality 환경이라 **CPI 연동 자체가 미구성**일 가능성이 높다.
그렇다면 **CPI 패키지 배포 + Communication Arrangement 설정**을 포함하는 별도 프로젝트 규모가 된다.

### 🟡 트랙 C — Inventory ID 배치+seq (트랙 B에 종속)

이슈 3. A안은 트랙 B 해결 필요. B안(API)은 독립 진행 가능.

> **트랙 A는 B/C와 무관하게 진행 가능하다.**
> 칭량 PoC가 목적이라면 **트랙 A 우선, 재고는 로컬 자재(`Material Origin = LOCAL`)로 우회**하는 접근도 검토할 만하다.

---

## 6. 다음 세션 시작 시 할 일

1. **BTP Cockpit → Destinations → `CPI_DESTINATION_TMN` 존재 여부 확인** (10초)
2. **`Integration Message Dashboard`** 열어 메시지 유무/상태 확인 → 트랙 B의 실제 범위 파악
3. **`Manage Collaboration Links`** 에서 `COLLABORATION_GOODS_ISSUE_CONFIRMATION` → `GOODS_ISSUE_CONFIRMATION` 매핑 확인 (칭량 필수 전제조건)
4. **중량계 설비의 OPC UA 서버 지원 여부 확인** → 트랙 A 착수
5. 위 "열린 질문" 3가지 업무 확인

---

## 7. 참고 문서 및 도구

### PDF 위치
```
SAP BTP Connectivity/
  04. Cloud Connector/Cloud Connector.pdf                    ← Access Control, 서브어카운트 추가
SAP Digital Manufacturing/
  Production Connectivity Model/Production Connectivity Model.pdf  ← OPC UA, Production Connector ★
  Execution/03. Manufacturing Configuration.pdf              ← Manage Next Numbers, 치환 파라미터 ★
  Execution/04. Manufacturing Master Data Management.pdf     ← 저장위치, Phase Details, Weighing Relevant
  Execution/05. Manufacturing Execution.pdf                  ← Weigh and Dispense Scale, Inventory ID ★
  Execution/06. Technical Configuration and Integration.pdf  ← Manage Business Settings, Collaboration Links
  Integration/Technical_Business_Custom.pdf                  ← CPI Destination, 통합 설정 ★
  POD 1.0/POD 1.0.pdf                                        ← Material Consumption 플러그인 설정 필드
  Edge/Edge.pdf, POD 2.0/POD 2.0.pdf, 기타
```

### 자주 인용한 페이지
| 문서 | 페이지 | 내용 |
|---|---|---|
| Production Connectivity Model | p.21 | Cloud Connector ↔ Production Connector 통신 방향 |
| 〃 | p.28~30 | Cloud Connector / Production Connector 오브젝트 생성 |
| 〃 | p.48 | Production Connector 지원 shop floor system 타입 |
| 05. Manufacturing Execution | **p.89~90** | **Weigh and Dispense Scale 전제조건 8단계 + 조작 절차** |
| 〃 | p.43~44 | Inventory ID 생성 규칙 |
| 04. Master Data Management | p.22 | Weighing Relevant |
| 〃 | p.26~27 | Phase Details, Production Process 필드 |
| 〃 | p.64~65 | 저장위치 타입 및 Integration |
| 03. Manufacturing Configuration | **p.23~27** | **Manage Next Numbers + 치환 파라미터 전체 목록** |
| 06. Technical Config | p.61~64 | Manage Business Settings (Integration / Inventory) |
| 〃 | p.9~10 | Collaboration Links (EWM vs 비-EWM) |
| Technical_Business_Custom | **p.58~60, 62** | **CPI_DESTINATION_TMN 생성 + P-user 권한** |
| Cloud Connector | p.54~73 | 서브어카운트 추가, Access Control |

### PDF 텍스트 추출 도구 (`_tools/`)

이 PDF들은 **서브셋 폰트 + 헥사 인코딩**이라 일반 도구로는 글자가 깨진다.
(이 PC에는 poppler / python 도 없음)
`_tools/PdfText.cs` + `_tools/Extract-PdfText.ps1` 이 폰트별 ToUnicode CMap을 파싱해 정확히 복원한다. .NET만 사용.

```powershell
cd C:\SAP\workspace\docs\Home
.\_tools\Extract-PdfText.ps1 -OutDir .\_out `
  -Pdf ".\SAP Digital Manufacturing\Execution\05. Manufacturing Execution.pdf"
```

- 출력: `<OutDir>\<파일명>.txt`, **`<<<PAGE n>>>`** 마커로 PDF 페이지 번호 표시
- 400페이지 기준 1~20초
- 추출 후 Grep/ripgrep으로 검색

---

## 8. 세션 1 요약 한 줄

> **칭량은 DM 표준 기능이고, EWM 미통합·Process 플랜트·Weighing Relevant까지 전제조건이 갖춰져 트랙 A(저울 연결)는 즉시 착수 가능하다.
> 다만 S/4HANA ↔ DM CPI 파이프가 `CPI_DESTINATION_TMN` 누락으로 막혀 있어, 저장위치 확보와 Inventory ID 배치+seq 커스터마이징(트랙 B/C)은 그 해결이 선행되어야 한다.**
