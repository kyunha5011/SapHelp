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

### ⚪ 이슈 1 — `Manage Integration Workflows` 앱 오류 (우선순위 낮음으로 재평가)

> **2026-08-11 정정:** 이 앱과 `INVCON02/03`은 **IDoc + SAP Cloud Integration 기반 시나리오용**이다.
> 우리 랜드스케이프(**S/4HANA Cloud Public Edition**)는 **IDoc도 CPI도 사용하지 않고 DM과 직접 통합**된다.
> > "Unlike with the integration to SAP ERP or SAP S/4HANA, **no IDocs or SAP Cloud Integration are used**
> > for the integration to SAP S/4HANA Cloud Public Edition. The SAP Digital Manufacturing for execution
> > system is **directly integrated** with SAP S/4HANA Cloud Public Edition."
> > — `execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep.pdf` p.42
>
> 따라서 이 앱 오류는 **우리 통합의 차단 요인이 아니다.** 아래 내용은 참고용으로만 남긴다.
> 실제 통합 차단 요인은 **이슈 2 (`SAP_COM_0263`)** 이다.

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

### 🔴 이슈 2 — S/4HANA Cloud Communication Arrangement 미설정 ★ 실제 차단 요인

**증상 (2026-08-11 재현):** S/4HANA Cloud에서 **311 이전전기** 후 Output이 생성되었으나 DM으로 전달 실패.
Material Document `4900000028 / 2026 / 0001`, 자재 `Lotte Raw Material 02 (LTB-RM-02)`, 7.000 KG

```
No active outbound service for appl. obj. 490000002820260001,
outp. type MMIM_MATDOC_GDSMVMT_ESOA, BuPa .
```

**원인:** **`SAP_COM_0263` (Material Document Outbound Notification Integration)** Communication Arrangement가
없거나 Outbound Service가 비활성. 메시지 끝의 **`BuPa .` 가 비어 있는 것**은 통신 시스템에
**Business Partner 미할당** 정황.

> 출처: `execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep.pdf` p.16~18, p.42~44

**311은 올바른 선택이다.** Individual 모드의 지원 goods movement type (p.43):

| 방향 | Movement Type | 시나리오 |
|---|---|---|
| **Inbound (S/4 → DM)** | **311** | **Floor stock receipt** ← 지금 하려는 것 |
| Outbound (DM → S/4) | 261 | Floor stock consumption |
| Outbound (DM → S/4) | 312 | Floor stock return |

> 311 전기 시 S/4가 `MMIM_MATDOC_GDSMVMT_ESOA` 아웃바운드 메시지를 트리거하고,
> DM의 production storage location에 floor stock이 생성되며 **Inventory ID가 함께 생성**된다.
> 배치관리 자재면 **Batch Number도 함께 생성·표시**된다. (p.44)

#### 해결 절차

**전제조건**
- S/4HANA Cloud에서 `SAP_BR_ADMINISTRATOR` 역할 보유
- BTP Cockpit의 DM 서브어카운트에 **Service Instance + Service Key** 생성
- S/4HANA Cloud에 **Communication User** 생성
- S/4HANA Cloud에 **Communication System** 생성
- **Communication System에 Business Partner 할당** ← `BuPa .` 공란 관련

**A. Communication Arrangement 생성** (`Communication Arrangements` 앱)
1. `New` → 시나리오 **`SAP_COM_0263`** (Material Document Outbound Notification Integration) 선택
2. `Arrangement Name` 자동 입력됨 → `Create`
3. `Common Data` → 앞서 만든 `Communication System` 선택
4. **`Outbound Services` → `Service Status` 가 `Active` 인지 확인** ← 에러 메시지가 가리키는 지점
5. `Material Document – Receive Notification` 서비스의 **`Path`** 입력:
   `/internal/ws?X-Identity-Zone-Subdomain=<subdomain>`
6. `Additional Properties` → **플랜트 번호(LB01)** 와 **movement type(311)** 입력
7. `Save`

**B. Output Parameter Determination 설정** (`Output Parameter Determination` 앱)
1. `Select Business Rules` → `Show Rules For` = **`Goods Movement`**, `Determination Step` = **`Output Type`**
2. `Maintain Business Rules` → `Edit`
3. `Table Contents` → `Insert New Row`
4. `Output Type` → `Direct Value Input` → **`MMIM_MATDOC_GDSMVMT_ESOA`** (Goods Movement ESOA) 선택
5. 해당 행에 `Direct Value Input` 으로 설정:
   - **`Print Active` = `X(Yes)`**
   - `Plant` = 연동 대상 플랜트
   - **`Movement Type` = `311`**
6. 행 선택 후 **`Activate`**

> 추가 메모: `Print via Output Control` 이 체크되어야 goods movement가 DM으로 전기된다 (p.42).
> Consolidated 모드에서만 `API_MATERIAL_STOCK_SRV` 기술 서비스 활성화가 필요하다 — **우리는 Individual이라 불필요.**

#### 🔍 근본 원인 규명 (2026-08-11 세션 2)

`SAP_COM_0263` 설정 자체는 **전부 정상**이었다. 실제 원인은 **플랜트 BP 미완성**이다.

**검증된 정상 항목 (재확인 불필요)**

| 항목 | 값 |
|---|---|
| Arrangement Editing Status / Outbound Service Status | Active / **Active** |
| Host Name | `api.test.us20.dmc.cloud.sap` — 문서 p.9 규칙과 일치 (아래 참조) |
| Path | `/internal/ws?X-Identity-Zone-Subdomain=cloud-platform-integration-partner-p300005-qhzagpq9` |
| Logical System / Business System | `DMTESTSYS` / `DM_TEST_SYS` |
| Users for Inbound | `DM_COM_USER` (User ID and Password) |
| Users for Outbound | `sb-da3d1273-...\|dmc-services-**quality**!b257` (서비스 키 clientid) |
| Additional Properties | Plant `LB01`, Movement Type `311` |
| Communication System → Business Partners 탭 | BP **`100050`** "Plant LB01 as Business Partner" 등록됨 |

> **API 호스트 규칙** (`execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep.pdf` p.9):
> `https://api.<datacenter>.dmc.cloud.sap` = **production**
> `https://api.test.<datacenter>.dmc.cloud.sap` = **quality**
> → `api.test.us20...` 는 `us20-quality` 테넌트에 대응하는 **정상값**이다. `test`라는 단어에 속지 말 것.
> Host Name은 서비스 키의 **`public-api-endpoint`** 값을 넣는 자리다 (p.9~10).

**🔴 실제 원인: BP `100050`의 `Roles`가 비어 있음**

`Manage Business Partner Master Data`에서 확인 결과 **Business Partner Role이 0건**.
주소도 `Country/Region: South Korea (KR)` 외 Street·City·Postal Code가 모두 공란.

플랜트 BP는 **3단계**가 모두 필요한데, 3번만 되어 있었다:

| 단계 | 상태 |
|---|---|
| 1. BP 생성 + **Customer 역할** 부여 | 🔴 **역할 없음** ← 근본 원인 |
| 2. **플랜트 LB01 ↔ BP 할당** (`Define Shipping Data for Plants`) | 🔴 미확인/미설정 (1이 안 되면 불가) |
| 3. Communication System `Business Partners` 탭에 BP 추가 | ✅ 완료 |

**연쇄 구조:**
```
Customer 역할 없음 → 고객번호 미존재 → Define Shipping Data for Plants의
"Customer No Plant"에 입력 불가 → 플랜트↔BP 연결 없음 → 311 전기 시
수신자 BP 도출 실패 → "BuPa ." 공란 → Role·Recipient 공란
→ "No active outbound service"
```

**조치 순서**

1. **주소 보완** — Customer 역할 추가 시 City 등이 필수로 요구될 가능성이 높다
2. **Customer 역할 추가** — `Manage Business Partner Master Data` → BP 100050 → `Roles` → Edit
   - **`FLCU01` Customer** 가 핵심 (`Customer No Plant`가 고객번호를 요구하므로)
   - Sales Area 데이터(Sales Org / Distribution Channel / Division)가 함께 요구될 수 있음
   - `FLCU00` Customer (Fin. Accounting)는 Company Code 데이터 필요
   - ⚠️ 최소 요건 조합은 문서에 없음. 저장 시 시스템 메시지를 따를 것
3. **플랜트에 할당** — `Manage Your Solution` → `Configure Your Solution` →
   **`Define Shipping Data for Plants`** 검색 → `Plnt`에서 `LB01` 더블클릭 →
   `Detailed information` → **`Customer No Plant`** 에 고객번호 입력 → Save
   > 이 구성 오브젝트는 SAP Help에서 Brazil(Business Place) 섹션에 색인돼 있으나
   > **브라질 전용이 아니라 범용**이다. Public Edition에서 플랜트↔BP를 잇는 표준 수단.
   > 현재 `Partner Demo **Customizing** GVA/100` 클라이언트이므로 구성 변경 가능.
4. **311 신규 전기** (`Retry` 아님 — Output 결정은 전기 시점에 확정됨)
5. **성공 판정**: Output Management의 `Role`·`Recipient` 컬럼이 채워지고
   Status가 `Successful` → DM `Manage Floor Stocks`에 재고 + Inventory ID·Batch Number 생성

> 💡 BP는 **기존 100050을 고쳐 쓸 것**. 새로 만들면 Communication System 등록도 다시 해야 한다.

#### 다른 마스터데이터도 각각 Communication Arrangement가 필요하다 (p.3)

| 대상 | Communication Scenario |
|---|---|
| Material(자재) | `SAP_COM_0009` |
| Material classification | `SAP_COM_0163`, `SAP_COM_0309` |
| BOM | `SAP_COM_0105` |
| **Goods movement** | **`SAP_COM_0263`** ← 지금 필요 |
| Batch number | `SAP_COM_0337` |
| Recipe / routing / production version | `SAP_COM_0519` |
| Process and production order | `SAP_COM_0522` |
| Material stock | `SAP_COM_0164` |
| Quality inspection / Inspection lot / QM defect codes | `SAP_COM_0318` / `SAP_COM_0110` / `SAP_COM_0153` |

> 완전한 자재 복제에는 **`SAP_COM_0009` + `SAP_COM_0163` + `SAP_COM_0309` 3개 모두** 필요하다 (p.11).

### 🟡 이슈 2-1 — 저장위치 0건

`Manage Storage Locations` 0건 (Plant LB01). 저장위치는 **독립 복제 대상이 아니며**,
ERP에서 전송되는 **자재/오더에 저장위치 데이터가 실려 있으면 DM이 자동 생성**한다.
수동 생성도 가능하나 **양쪽 코드가 동일해야** 매핑된다.
이 두 경로로 생성된 저장위치는 DM이 **ERP-managed 또는 local** 로 간주 (EWM-managed 아님).
> 출처: `04. Manufacturing Master Data Management.pdf` p.65

→ 이슈 2의 Communication Arrangement들이 설정되면 자연히 해소될 가능성이 높다.

**확인 방법:** `Integration Message Dashboard` 앱 → 메시지 유무 및 `Failed` 상태 확인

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
| ~~A~~ | ~~`INVCON03` Custom XSLT~~ | ❌ **2026-08-11 폐기.** INVCON02/03은 **IDoc 기반**이며 S/4HANA Cloud Public Edition은 IDoc을 쓰지 않는다 (이슈 1 참조). 이 랜드스케이프에서는 무의미 |
| **B (사실상 유일)** | 칭량 후 **`/inventories`, `/inventories/bulkCreate` API**로 소분 재고 생성 시 **inventory ID 직접 지정** | `Third-Party Inventory Management: NO` 때문에 **DMC origin만** 가능. ERP origin 필요 시 스위치 변경 |

> ⚠️ **A안 폐기로 선택지가 B안 하나로 줄었다.** 아래 "열린 질문 1"의 답이 NO라면 커스텀 개발 자체가 불필요해지므로,
> **B안 착수 전에 업무 확인을 먼저 하는 것이 비용 대비 유리하다.**
>
> 참고: 311 전기가 정상 동작하면 DM이 **Inventory ID와 Batch Number를 자동 생성**한다
> (`execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep.pdf` p.44).
> 이때 Inventory ID는 `Manage Next Numbers`의 `Inventory Receipt` 패턴을 따르며, 배치는 **별도 필드**로 보유한다.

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

### 🟠 트랙 B — S/4HANA Cloud ↔ DM 통합 (원인 특정 완료, 해결 가능)

이슈 2. **S/4HANA Cloud 측 Communication Arrangement 설정**이 전부다.
CPI 패키지 배포는 **불필요**하다 (Public Edition은 직접 통합).

| # | 작업 | 상태 |
|---|---|---|
| 1 | BTP DM 서브어카운트에 Service Instance + Service Key 생성 | ✅ (clientid 확인됨) |
| 2 | S/4HANA Cloud에 Communication User 생성 | ✅ `DM_COM_USER` |
| 3 | S/4HANA Cloud에 Communication System 생성 | ✅ `DM_TEST_SYS` |
| 4 | **`SAP_COM_0263`** Arrangement, Outbound Service **Active** | ✅ 확인 완료 |
| 5 | Communication System `Business Partners` 탭에 BP 추가 | ✅ BP `100050` |
| **6** | **BP `100050`에 주소 보완 + Customer 역할(`FLCU01`) 추가** | 🔴 **← 여기서 막힘** |
| **7** | **`Define Shipping Data for Plants` → LB01의 `Customer No Plant`에 할당** | 🔴 |
| 8 | 311 신규 전기 → `Role`·`Recipient` 채워지는지 확인 | ⬜ |
| 9 | DM `Manage Floor Stocks`에 재고 생성 확인 | ⬜ |
| 10 | `Output Parameter Determination` 룰 재확인 (필요 시) | ⬜ |
| 11 | 자재/BOM/오더용 나머지 Communication Arrangement (`SAP_COM_0009` 등) | ⬜ |

### 🟡 트랙 C — Inventory ID 배치+seq

이슈 3. A안 폐기로 **B안(API)만 남음**. 단, **"열린 질문 1" 업무 확인이 선행되어야 한다** —
답이 NO면 이 트랙 자체가 불필요하다.

> **트랙 A는 B/C와 무관하게 진행 가능하다.**
> 칭량 PoC가 목적이라면 **트랙 A 우선, 재고는 로컬 자재(`Material Origin = LOCAL`)로 우회**하는 접근도 검토할 만하다.

---

## 6. 다음 세션 시작 시 할 일

1. **BP `100050`에 주소 보완 + Customer 역할(`FLCU01`) 추가** ← 최우선 (이슈 2의 근본 원인)
2. **`Define Shipping Data for Plants`에서 LB01의 `Customer No Plant`에 할당** → **311 신규 전기**
   → Output Management의 `Role`·`Recipient` 컬럼이 채워지면 성공
3. **`Manage Collaboration Links`** 에서 `COLLABORATION_GOODS_ISSUE_CONFIRMATION` → `GOODS_ISSUE_CONFIRMATION` 매핑 확인 (칭량 필수 전제조건)
4. **중량계 설비의 OPC UA 서버 지원 여부 확인** → 트랙 A 착수 (트랙 B와 무관하게 진행 가능)
5. **"열린 질문 1"(배치+seq가 하드 요구사항인가) 업무 확인** → 트랙 C 필요 여부 결정
6. (참고) `Integration Message Dashboard` 로 메시지 흐름 모니터링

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
| Technical_Business_Custom | p.58~60, 62 | CPI_DESTINATION_TMN 생성 + P-user 권한 (Public Edition에는 불필요) |
| **execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep** | **p.3** | **Communication Scenario 전체 목록 (SAP_COM_xxxx)** |
| 〃 | **p.16~18** | **SAP_COM_0263 설정 + Output Parameter Determination 절차** |
| 〃 | **p.42~44** | **Public Edition은 IDoc/CPI 미사용 · Individual 모드 지원 movement type · 311 시나리오** |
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

## 8. 요약 한 줄

> **칭량은 DM 표준 기능이고, EWM 미통합·Process 플랜트·Weighing Relevant까지 전제조건이 갖춰져 트랙 A(저울 연결)는 즉시 착수 가능하다.
> S/4HANA Cloud Public Edition은 IDoc/CPI 없이 DM과 직접 통합되며, 311 전기가 DM에 도달하지 않는 원인은
> `SAP_COM_0263` Communication Arrangement 미설정으로 특정됐다 — S/4 측 설정만으로 해결 가능하다.
> Inventory ID 배치+seq는 IDoc 경로(A안) 폐기로 API 방식(B안)만 남았으며, 업무 요구사항 확인이 선행되어야 한다.**

---

## 9. 시연 시나리오 검증 현황

> 기준 문서: `lotte-bio/deliverables/03-시연시나리오.md`
> 시연 일정: 2026-08-21(금) 09:30~11:30

### 장면별 검증 상태

| 장면 | 내용 | 시간 | 검증 상태 | 비고 |
|---|---|---|---|---|
| 1 | 생산오더 조회와 표준 조회 범위 | 5분 | ✅ 완료 | `Manage Orders`에서 Batch 컬럼 표시 확인. 배치 `2508001`/`2508002` 정상 |
| 2 | 동일 배치 오더 통합 조회 (`OrderGroupList` 위젯) | 7분 | ⬜ 위젯 개발 필요 | 커스텀 POD 2.0 위젯 개발 대상 |
| 3 | 칭량 작업목록과 작업지시서 (Dispatching) | 5분 | 🟡 부분 확인 | 배차 동작은 확인. Auto/수동 Dispatch 설정 보완 필요 (아래 상세) |
| 4 | 칭량 작업 (저울 연동, 전자서명) | 10분 | ⬜ 미검증 | 다음 세션에서 검증 예정 |
| 5 | 여러 오더 칭량 Phase 순서화·배차·모니터링 | 5분 | 🟡 부분 확인 | 배차 동작은 확인. 수동 Dispatch 권장 (아래 상세) |
| 6 | 동시 칭량 배타 통제 (`WeighingExclusiveCheck`) | 5분 | ⬜ 확장 개발 필요 | 커스텀 플러그인 개발 대상 |
| 7 | 자재투입 | 7분 | ⬜ 미검증 | |
| 8 | 실적·마감·제품 입고 | 8분 | ⬜ 미검증 | |

### 장면 3·5 Dispatching 상세 — 확인된 사항과 미해결

**확인된 사항**

- `Dispatching and Monitoring` 앱에서 Auto Dispatch 동작 확인
- **Active Orders** (미래 일자)로 해야 정상 배차됨. 과거 일자 오더는 **Backlog Orders (Past Due Orders)** 선택 필요
- 배차 시 계단식 Gantt 바 표시 확인
- `Manage Orders`에서 오더 목록, Work Center, Batch 등 정상 표시

**미해결 사항**

| # | 이슈 | 원인 | 해결 방향 |
|---|---|---|---|
| D-1 | **Auto Dispatch 시 올바른 Resource에 배치 안 됨** | Operation Activity의 `Default Resource`가 비어있어서 Resource 목록 순서대로 배치됨 | 아래 D-2 참조. 시연은 수동 Dispatch 권장 |
| D-2 | **Operation Activity의 Default Resource가 자동으로 안 채워짐** | ERP에서 오더 수신 시 Work Center만 전달. `Manage Work Centers`에서 REO Default 설정해도 Operation Activity에 전파 안 됨 | 수동 설정 또는 다른 경로 추가 조사 필요 |
| D-3 | **`_1` 중복 Resource** (LBPRD01_1, LBWGH01_1, LBWGH02_1) | ERP Work Center 수신 시 DM에 자동 생성된 중복 Resource | 시연 전 정리 필요 — 불필요 Resource Disable 또는 삭제 |
| D-4 | **작업시간(Duration) 미설정** | ERP 레시피 Phase에 Standard Values 없음 → Gantt 바가 뭉침 | ERP `Manage Master Recipes` → Phase별 Standard Values 입력 (WEIGH 30분, DISPENSE 20분, PROCESS 60분 권장) |
| D-5 | **Shift Plan 미설정** | Resource에 Shift 할당 없음 → Gantt에 근무시간 블록 미표시 | `Manage Resources` → Shift Assignment 탭에서 Shift 할당 |

**시연 권장 방식**

- **수동 Dispatch (드래그 & 드롭) 권장** — WEIGH를 LBWGH01로, DISPENSE/PROCESS를 LBPRD01로 직접 배차하면서 설명
- Auto Dispatch는 Default Resource 문제로 올바른 Resource에 배치 안 되므로, 시연에서는 "이런 기능도 있습니다" 수준으로 언급만

### 오더 현황 (LB01 플랜트, 2026-08-12 기준)

| 배치 | 오더 | 자재 | Release Status | 용도 |
|---|---|---|---|---|
| `2508001` | 1000045 | LTB-SF-A | Released | 시연용 O-1 후보 (미래 일자 Aug 14) |
| `2508001` | 1000046 | LTB-SF-B | Releasable | 시연용 O-2 후보 (미래 일자 Aug 14) |
| `2508001` | 1000047 | LTB-SF-C | Releasable | 시연용 O-3 후보 (미래 일자 Aug 14) |
| `2508001` | 1000049 | LTB-SF-A | Released | 테스트용 (과거 일자) |
| `2508002` | 1000050 | LTB-SF-A | Releasable | Dispatching 테스트용 |
| `2508002` | 1000051 | LTB-SF-A | Releasable | Dispatching 테스트용 |
| `2508002` | 1000052 | LTB-SF-A | Releasable | Dispatching 테스트용 (미래 일자, Active Orders 테스트) |

### DM 설정 현황

**Work Center (Manage Work Centers)**

| Work Center | Description | Status | Default Resource (REO) |
|---|---|---|---|
| LBPRD01 | Lotte Production Room 1 | Enabled | 미확인 |
| LBWGH01 | Lotte Weighing Room 1 | Enabled | LBWGH01_1 (REO Default 설정했으나 Operation Activity에 전파 안 됨) |
| LBWGH02 | Lotte Weighing Room 1 | Enabled | 미확인 |

**Resource (Manage Resources)**

| Resource | Description | Resource Type | Shift Assignment | 비고 |
|---|---|---|---|---|
| LBPRD01 | Lotte Production Room 1 | DEFAULT | 미설정 | |
| LBPRD01_1 | 1 | DEFAULT | 미설정 | 중복 — 정리 대상 |
| LBWGH01 | Lotte Weighing Room 1 | DEFAULT | 미설정 | |
| LBWGH01_1 | 1 | DEFAULT | 미설정 | 중복 — ERP Capacity Category 001 |
| LBWGH02 | Lotte Weighing Room 1 | DEFAULT | 미설정 | |

### 시연 시나리오 검증 TODO (다음 세션)

- [ ] **장면 4 검증**: 칭량 POD 진입 → Weighing Relevant 확인 → 저울 Mock 연동 → 전자서명
- [ ] **D-4 해결**: ERP 레시피 Phase에 Standard Values(작업시간) 입력
- [ ] **D-5 해결**: Resource에 Shift Plan 할당
- [ ] **D-3 정리**: `_1` 중복 Resource 비활성화
- [ ] **장면 7 검증**: 자재투입 POD → Component Consumption List
- [ ] **장면 8 검증**: 실적 등록 → 마감 → 제품 입고 (GR)

---

## 변경 이력

- **2026-08-12 (세션 3):** 시연 시나리오 검증 시작. 장면 1(생산오더 조회) 완료.
  장면 3·5(Dispatching) 부분 확인 — Auto Dispatch 동작하나 Default Resource 미전파로 올바른 Resource 배치 안 됨.
  Active Orders(미래 일자)로 해야 정상 배차, Backlog 선택 시에도 동작 확인.
  시연은 수동 Dispatch 권장. ERP 레시피 Standard Values(작업시간) 미설정 이슈 확인.
- **2026-08-11 (세션 2-2):** `SAP_COM_0263` 설정은 전부 정상임을 확인. 실제 근본 원인은
  **플랜트 BP `100050`의 Customer 역할 누락**으로 규명. API 호스트 `api.test.*` 가 quality 정상값임도 확인.
- **2026-08-11 (세션 2):** 311 이전전기 실패 원인을 `SAP_COM_0263` 계열로 특정.
  Public Edition이 IDoc/CPI를 쓰지 않는다는 사실 확인 → 이슈 1 우선순위 강등, Inventory ID A안 폐기.
- **2026-08-11 (세션 1):** 최초 작성.
