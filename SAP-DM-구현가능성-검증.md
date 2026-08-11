# deliverables 구현 가능성 검증 — SAP Help PDF 대조

> 작성: 2026-08-12
> 검증 방법: `_tools/Extract-PdfText.ps1`로 SAP Help PDF 41개 전량 텍스트 추출(`_out/`, 약 5.4MB) 후
> `deliverables/` 19개 문서의 기술 주장을 원문과 1:1 대조
> 근거 표기: 페이지 번호는 추출 텍스트의 `<<<PAGE n>>>` 마커 기준

---

## 0. 한 줄 결론

개별 설정 지시(D-1~D-11)와 POD 2.0 개발 명세는 SAP 원문과 정확히 일치한다.
문제는 문서 사이를 잇는 **전제 3개**이며, 그중 2개는 대안 설계로 해소 가능하고 1개(재고 분할)는 제품 제약이다.

| # | 사안 | 판정 | 해소 경로 |
|---|---|---|---|
| 1 | POD 1.0 / POD 2.0 프레임워크 충돌 | 🔴 설계 불성립 | §5 대안(POD 2.0 + DPP)으로 **해소 가능** |
| 2 | D-12 Inventory ID `배치7+순번3` | 🔴 표준 불가 확정 | 요건 완화 또는 API 직접 채번 |
| 3 | ERP Communication Arrangement 누락 | 🔴 지시서 결락 | `10`에 절 신설 |
| 4 | A안 전제(소비 없는 칭량 분할) | 🔴 **제품 제약 — 대안으로도 불가** | 폴백 A 확정 권고 (§5-3) |

---

## 1. 🔴 POD 1.0 / POD 2.0 프레임워크 충돌

칭량 POD는 **POD 1.0에서만** 성립하는데, 그 위에 얹기로 한 확장은 **POD 2.0 전용**이다.

| 근거 | 원문 |
|---|---|
| `05. Manufacturing Execution` p.89 | "To enable the **Weigh and Dispense Scale** for a configured **Order POD**… 5. In the **POD Designer** app…" |
| `POD 1.0` p.130 | 저울 설정 7종(`Weigh Set Zero Button Visible`, `Indicator Current Weight` 등)은 **POD 1.0 Material Consumption 플러그인 속성** |
| `POD 1.0` p.14 | 알림 옵션 `Weigh and Dispense Scale Message` = POD 1.0 |
| `POD 2.0` 전문 | **"weigh"·"scale" 검색 결과 0건**(`Font Weight` 제외). Order POD Template은 Material Consumption 대신 **Component Consumption** 플러그인 사용(p.8) |
| `POD 2.0` p.180 | 업로드한 확장은 "**Manage PODs 2.0** 편집기 좌측 `Plugins` 탭"에만 노출 |

→ POD 2.0 액션 `WeighingExclusiveCheck`를 POD 1.0 칭량 POD의 액션 체인에 넣을 수 없다.

**영향 문서**: `12` D-8·D-13-1(6번), `02` §4-4, `13` §A1-9, `01` URS-063·076 대응.
**해소**: §5의 POD 2.0 + DPP 구성으로 전환하면 칭량 화면 자체가 POD 2.0이 되므로 충돌이 사라진다.

---

## 2. 🔴 D-12 Inventory ID `배치 7자리 + 용기 3자리` — 표준 불가 (확정)

| 확인 | 근거 |
|---|---|
| Replaceable parameter 전체 목록에 **배치 없음** | `03. Manufacturing Configuration` p.26~27<br>사용 가능: `{PLANT}` `{MATERIAL_NAME}` `{MATERIAL_VERSION}` `{MATERIAL_GROUP}`(SFC Release 전용) `{DATE_TIME[]}` `{ISO_DATE_TIME[]}` `{ONEDIGITYEAR}` `{WEEKOFYEAR}` 계열 `{PRIORITY}`·`{ORDER_NAME}`(SFC 계열 전용) `{SFC}`(Serialize/Relabel 전용) |
| Next Number **Extension**(SAP Note 3142639) 파라미터에도 배치 없음 | 같은 문서 p.25~26 — `PLANT, MATERIAL_NAME, MATERIAL_VERSION, MATERIAL_GROUP, PRIORITY, ORDER_NAME, ORDER_TYPE, SFC` |
| `INVCON03` Custom XSLT 우회는 **S/4HANA 한정** | `05. Manufacturing Execution` p.43 — *"if you use SAP S/4HANA"* |
| Public Edition은 IDoc/CPI 미사용 | `execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep` p.42 — *"no IDocs or SAP Cloud Integration are used… directly integrated"* |

[`12-설정지시-DM.md`](deliverables/12-설정지시-DM.md) D-12는 아직 "지원 여부 확인 필요"로 열어두었으나 **불가로 확정 가능**하며,
완료 기준(`2508001001`~`003`)은 표준 채번으로 달성할 수 없다.

**대안** — (a) `/inventories` API 생성 시 Inventory ID 직접 지정(§4 제약 확인) / (b) 배치를 독립 필드로 유지하고 ID 형식 요건을 업무적으로 해제.

---

## 3. 🔴 ERP Communication Arrangement가 지시서에 없음

`10`·`10A`·`11` 전체에 `SAP_COM_xxxx` **0건**이고, E-7은 Collaboration Links만 다룬다.
그러나 Public Edition은 오브젝트별 Communication Arrangement가 필수다.

| 대상 | Communication Scenario |
|---|---|
| 자재 | `SAP_COM_0009` (+ 분류 `0163`·`0309`) |
| BOM | `SAP_COM_0105` |
| **자재문서(goods movement)** | **`SAP_COM_0263`** |
| 배치 | `SAP_COM_0337` |
| 레시피·라우팅·생산버전 | `SAP_COM_0519` |
| 공정·생산오더 | `SAP_COM_0522` |
| 자재재고 | `SAP_COM_0164` |

> 출처: `execution_S4CloudPublic_EWM_Troubleshooting_Ex_Keep` p.3

[`SAP-DM-칭량-진행상황.md`](SAP-DM-칭량-진행상황.md)에서 311 전기 실패의 근본 원인이 `SAP_COM_0263` + 플랜트 BP의 Customer 역할 누락으로 규명됐으나,
deliverables는 그 발견(2026-08-11) 이전 버전(07-29~08-06)이라 미반영이다.
**영향**: `12` D-14 원자재 Floor Stock 수신, `10` E-7 역방향 6개 흐름의 완료 기준.

---

## 4. 🔴 "소비 없는 칭량 분할"은 API·DPP로도 불가 — 제품 제약

`14-실측계획-0순위.md`의 A안 전제(칭량 시점에 총량 유지한 채 레코드만 분할)를 표준·API 양쪽으로 확인했다.

### 4-1. DM 재고 모델에 "분할" 개념이 없다

Floor Stock 생성 경로는 6종뿐이다(`02. Manufacturing Processes` p.22).

| # | Receipt Scenario | Origin | 트리거 |
|---|---|---|---|
| 1 | Inventory Download from ERP | ERP | ERP goods movement (311/261 등) |
| 2 | Floor Stock Transfer from EWM | EWM | EWM warehouse task 확인 |
| 3 | Manual Receipt (`Manage Floor Stocks`) | DMC | `Create` 버튼 |
| 4 | Goods Receipt upon SFC Completion | — | SFC 완료 (Work Center / Operation Activity POD) |
| 5 | On-Demand Goods Receipt | — | Order POD / Post-Production Reporting POD GR |
| 6 | Goods Receipt Public APIs | — | `POST /inventory/erpGoodsReceipts`, `/inventory/ewmGoodsReceipts` |

**"분할"은 없다.** 전문 검색에서도 `split` / `repack` / `subdivide` 관련 재고 기술 0건.
재고 총량을 줄이는 표준 경로는 **소비(GI)뿐**이며, 소비하면 ERP `261`이 나간다
(*"the system deducts the consumed quantity from the Quantity on Hand… and synchronizes this information back to your integrated ERP systems"* — 같은 문서 p.23).

### 4-2. `/inventories` API로 만들어도 원본이 안 줄어든다

| 확인 | 근거 |
|---|---|
| `/inventories`, `/inventories/bulkCreate` **및 생산 프로세스의 동일 서비스** 존재 | `05. Manufacturing Execution` p.39 / `06. Technical Configuration` p.62 |
| `Third-Party Inventory Management = No`(현재)에서도 **DMC origin 생성은 가능** | `06. Technical Configuration` p.62 — *"in addition to creating stocks of **DMC** origin, you can create stocks of ERP or EWM origins"* |
| ERP origin으로 만들면 **ERP 재고가 증가** | `05. Manufacturing Execution` p.42 — *"For ERP stocks created in the system, the respective stock is **transferred to an integrated ERP system where the increased inventory will be visible**"* |
| 원본 **ERP stock은 read-only** — 임의 차감 불가 | 같은 문서 p.39. 예외는 `RTN-INV_CHANGE`(반납), `SCR-SCRAP`(폐기), 데이터필드·코멘트뿐 |
| 배치관리 원자재는 **DMC/local floor stock 생성 자체가 불가** | `02. Manufacturing Processes` p.22 Note — *"You can't receive local floor stocks for **batch-managed materials that have ERP as the Source** in the respective batch configuration in the Manage Next Numbers app"* |
| `Third-Party Inventory Management = Yes` 전환은 위험 | `06. Technical Configuration` p.63 Note — *"recommended to enable this feature **only when you're using a third-party system as the single source of inventories**"* → S/4 직접 통합과 병행 부적합 |

**귀결**: 칭량용기 재고를 API로 만들면 원자재 100 KG는 그대로 남고 B1 5.0 + B2 5.5가 더해져 **총 110.5 KG로 이중 계상**된다.
줄이려면 소비해야 하고, 소비하면 애초의 "소비 없는 분할"이 아니다.

→ **T0-1 폴백 A(소비 시점 = 칭량)를 사실상 확정으로 보고 설계·대본을 준비하는 것이 안전하다.**

---

## 5. 대안 설계 — POD 2.0 + DPP(Design Production Processes)

"POD 1.0 칭량 플러그인을 써도 어차피 소비다. 그럼 POD 2.0을 쓰고 DPP·API로 중량을 받자"는 방향을 검증했다.
**중량 수집 부분은 전부 성립하며, §1 프레임워크 충돌까지 함께 해소된다.**

### 5-1. 성립하는 것 ✅

| 요소 | 근거 |
|---|---|
| POD 2.0 **표준 `Production Process` 액션** — 커스텀 코드 불필요 | `POD 2.0` p.135 — *"This action triggers a defined production process for an SFC, order, or lot directly from the POD"* |
| `Call Type` 동기/비동기 선택 | 같은 페이지 |
| `Input Parameters` — Constant / Variable / Expression. Variable로 `Material`·`Material Version`·`Operation`·`Order` 전달 | `POD 2.0` p.136 |
| **`Store Output as New Variable`** → 프로세스 출력이 POD 변수가 되어 화면에 표시 | `POD 2.0` p.148~149 |
| 커스텀 액션에서 직접 호출도 가능 | `POD 2.0` p.171 — `await ApiClient.internal.processengine.start(oRequest)` |
| Cloud 프로세스가 **Production Connector의 indicator read/write 내장 서비스** 사용 가능 | `03. Design Production Processes` p.3 서비스 표 |
| Production Connector 런타임에서 **shop floor services (OPC UA methods)** 사용 가능 | 같은 표 |
| `Weigh and Dispense Scale Read` 서비스는 DPP 서비스이므로 POD 1.0 전용이 아님 | `05. Manufacturing Execution` p.89 1번 항목 |
| 재고 생성 서비스가 생산 프로세스에 존재 | `05. Manufacturing Execution` p.39 — *"or their respective **services in production processes**"* |

동기 프로세스로 구성하면 후속 액션 전에 POD 변수가 갱신된다(`POD 2.0` p.149 Caution).

### 5-2. 이 구성의 이점

1. **§1 해소** — 칭량 화면이 POD 2.0이 되므로 `WeighingExclusiveCheck`(URS-076)와 `OrderGroupList`를 같은 프레임워크에 배치할 수 있다. `13-구현지시-DM확장.md`를 폐기하지 않아도 된다.
2. **URS-063 강제 차단**도 같은 POD 2.0 액션 체인에서 `ActionContext.abort()`로 처리 가능.
3. **D-11 Alert 자동 조건 평가**(유효기간·재고 부족)를 Alert Service를 소비하는 생산 프로세스로 구현 가능 — `12` D-11의 "Custom Action + Alert" 항목이 표준 경로로 정리된다.
4. 저울 지표 매핑이 POD 플러그인 속성이 아니라 프로세스 안에 있어 **재사용·시험이 쉽다**.

### 5-3. 이 구성으로도 안 되는 것 ❌

§4 그대로다. 중량은 받을 수 있으나 **그 중량으로 "소비 없는 새 재고"를 만들 수는 없다.**
따라서 대안 설계의 최종 형태는 다음이 된다.

```
POD 2.0 칭량 POD
 ├ Component Consumption List / Form        ← 표준 (POD 2.0)
 ├ [칭량] 버튼 → Production Process 액션
 │     └ 프로세스: Production Connector indicator read (저울 중량)
 │              → 출력 파라미터(중량·UoM·Tare)
 │              → Store Output as New Variable → 화면 표시·소비 수량 자동 채움
 ├ WeighingExclusiveCheck 액션 (Start 앞에 배치)   ← POD 2.0 확장
 ├ Data Collection Group Table               ← 표준 (POD 2.0)
 └ Electronic Signature                      ← 표준

소비 전기는 칭량 시점에 1회 (= 폴백 A). 원자재 컴포넌트를 0010 WEIGH에 할당.
0020 DISPENSE는 스캔·확인 절차로 재정의.
용기 식별은 라벨 + Data Collection(또는 소비 기록 custom field)으로 대체.
```

**연쇄 영향** — 아래는 롯데 협의가 필요하다.

| 영향 | 내용 |
|---|---|
| 인수인계(URS-078~084) | "칭량 후 아직 재고" 상태가 없어지므로 재고 이동 기반 인수인계 시나리오 재설계 |
| URS-024·025·027 | 칭량용기가 Inventory 레코드가 아니게 되면 판정 하향 검토 (Fit → Partial) |
| `05-고객제안요청-답변초안.md` A1 | 용기별 Inventory ID를 전제하므로 **고객 발송 전 수정 필수** |
| 제품 입고 측(URS-122·123·126) | **영향 없음** — GR 경로는 표준이며 용기별 Inventory ID 유효 |

### 5-4. 남은 확인 항목

| # | 확인 | 방법 |
|---|---|---|
| P-1 | DPP 서비스 라이브러리에 재고 생성/소비 서비스가 실제 노출되는가 | 보유 PDF에 서비스 카탈로그 목록 없음 → `Design Production Processes` 앱에서 실물 확인 |
| P-2 | Production Connector indicator read 서비스로 Mock 저울 값이 프로세스 출력까지 오는가 | `15` T1-3을 이 구성으로 재작성하여 실측 |
| P-3 | POD 2.0 Component Consumption Form의 수량 필드를 POD 변수로 자동 채울 수 있는가 | POD Designer 실환경 확인 (`POD Variable Path` 속성 유무) |
| P-4 | 동기 프로세스 응답 지연이 현장 조작감에 허용되는가 | 리허설 계측 |

---

## 6. ✅ 원문과 일치하여 구현 가능한 것

| 항목 | 근거 |
|---|---|
| D-1 Plant `Manufacturing Terminology = Process`, `Local = Yes` | `03. Manufacturing Configuration` p.13 |
| D-2 `Inventory Management Mode`(Individual/Consolidated), `Batch Level`, Third-Party Inventory | `06. Technical Configuration` p.61~64 |
| **D-4 BOM Threshold 입력** | `04. Master Data Management` p.27 — *"**Edit** the lower and upper threshold tolerances… in the **Material Consumption** tab"* → D-4의 "입력 컨트롤 미검증" 우려는 문서상 해소 |
| D-4 Threshold는 경고만·차단 안 함 | `05. Manufacturing Execution` p.115 — *"threshold values are only indicative"* |
| D-5 Recipe linear sequence, 오더 다운로드 시 플래그 복사 | `04. Master Data Management` p.26 |
| D-6 Manage Resources의 `Custom Data`·`Asset Model` 섹션 | `04. Master Data Management` p.52 |
| D-6A Scheduling Profile, Find Slot / Infinite, drag&drop, Backward Update(destination + `API_PRODUCTION_ORDERS`) | `Resource Orchestration` p.10 |
| **D-7 저울 8단계** | `05. Manufacturing Execution` p.89 원문 8단계와 **완전 일치** |
| `12A`의 Material Consumption 공통 전제 4종 | 같은 페이지 — `Production_Operator`, `COLLABORATION_GOODS_ISSUE_CONFIRMATION`, 재고 다운로드, `Manage User Assignments` Work Center 배정 |
| D-8 Data Collection → Phase Details의 `Data Collection` 탭 | `04. Master Data Management` p.27 |
| D-9 전자서명 | `Electronic_Signature_Sign` 역할, OIDC 앱, `DM_ESIGNATURE_IDP` Destination, *"can only be collected **once per SFC, operation activity, and reason**"* (`POD 1.0`) |
| D-11 Alerts | `Manage Alert Configurations`는 타입·스키마·심각도·상태 정의, 발생은 Alert Service / `Raise Alert` 플러그인 (`03. Manufacturing Configuration` p.35 영역) |
| **`13` POD 2.0 개발 명세 전반** | `extension.json` widgets/actions·`modulePath`, 네임스페이스 규칙(`sap/` 금지·루트 중복 금지·100자), `ActionContext.abort()`, async `execute`, `ApiClient.internal.*`, ZIP/TAR/TGZ 5MB, `Manage PODs 2.0` → `Extensions` → `Create` — 전부 원문 일치 |
| MDO 설계 | `dmci/v4/extractor/$metadata` 확인, `Order` MDO에 `Batch` 존재(ERP 전송·수정 불가), `SfcStepStatus`에 Material·Batch 없음, **Inventory MDO 없음**, MDO는 read-only·비실시간 → `13`의 M-4·M-6·M-A7 문제 인식 정확 |
| Process Order 로컬 생성 불가 / GR은 외부 ERP 배포 오더만 | `05. Manufacturing Execution` p.2·p.91 인용문 원문 확인 |
| T0-2 GR 3분할 | `05. Manufacturing Execution` p.91 — *"one or multiple goods receipts… post **partial quantity**"* |

---

## 7. 🟡 보완 필요

| 항목 | 내용 |
|---|---|
| **D-10 인쇄 난이도 과소평가** | 템플릿은 Adobe Forms(XDP) / XSL / ZPL / Loftware(PAS) 중 하나로 **별도 제작**하고 `Data Acquisition`·`Formatter` 서비스를 지정해야 한다(SAP Note 2887220·2889133·2921252). `02. Manufacturing Processes` p.56. `12` D-10에는 이 요건이 없어 한 줄 작업처럼 보인다 |
| **GR 전제 누락** | `COLLABORATION_PROC_ORDER_GOODS_RECEIPT` → `PROC_ORDER_GOODS_RECEIPT` 매핑 필수(`05. Manufacturing Execution` p.91). `12`·`12A` 어디에도 없음(`12A`는 GI 링크만 기재) |
| **Production Connector 설치 절차** | 보유 PDF에 본문 없음(`Production Connectivity Model` p.22 `Pre-configurations and Configurations`가 이미지맵이라 미추출). 현장 Windows 서버·인증서 CN=FQDN·Cloud Connector Access Control 포함 시 D-7 2번은 체크리스트 한 줄이 아니라 별도 워크스트림 |
| **Resource Orchestration Phase 단위** | RO 문서에 "phase" 단어 **0건**, 전부 "operation" 기준. Phase 단위 배차는 `[추정]` — `15` T1-2 실측 유지가 적절 |
| **DM 로컬 Recipe 생성** | 원문은 Routing에 대해서만 *"create and manage"*, Recipe는 *"**view** recipes imported from…"*(`04. Master Data Management` p.26). `02` §5의 "Recipe·Phase(로컬)"과 `10` E-6의 "DM 임시 레시피 생성" 폴백은 근거가 약함 |
| **`06`의 `LOIPRO05` IDoc 경로 / `02` §5의 CPI** | Public Edition에서는 성립하지 않음. `06`은 롯데 ERP 제품 미확인 전제라 조건부 유효하나 전제를 명시해야 함 |

---

## 8. 문서별 판정

| 문서 | 판정 |
|---|---|
| `12A-저울연동-Weigh버튼-진단.md`, `14-실측계획-0순위.md` | 원문 정확도 높음. 그대로 사용 가능 |
| `13-구현지시-DM확장.md` | POD 2.0 API 명세는 정확. §5 대안 채택 시 **적용 대상 POD가 성립하므로 유지 가능** |
| `12-설정지시-DM.md` | D-1~D-11 정확. **D-12 불가 확정, D-13-1 재작성 필요** |
| `10-설정지시-ERP.md`, `10A-시연-ERP-마스터설정.md` | **Communication Arrangement 절 신설 필요** |
| `11-설정지시-BTP.md` | B-4 정확. B-2는 POD 프레임워크 결정에 종속 |
| `01-FitGap-종합.md`, `02-기능프로세스-정의서.md` | 인용 정확. §4-4·URS-024·025·027·063·076 재검토 필요 |
| `06-캠페인-연동-질의대응.md` | 롯데 ERP 미확인 전제 하에 유효 |
| `15`~`17` 실측계획 | 항목 선정 타당. T1-3은 §5 구성으로 재작성 필요 |

---

## 9. 권고 실행 순서

1. **§5 대안 채택 여부 결정** — `12`·`13`·`02`·`11`·`15`를 전부 좌우하므로 최우선
2. **폴백 A를 기본 설계로 전환** — 소비 시점 = 칭량. `05` A1 고객 발송 전 수정
3. **`10`에 Communication Arrangement 절 추가** + 진행상황 문서의 플랜트 BP 조치 반영
4. **D-12 완료 기준 하향** — 표준 불가 확정으로 정리하고 `05` A6 답변 재검토
5. `12` D-10에 템플릿 포맷·SAP Note 요건, D-13·D-14에 GR Collaboration Link 추가
6. §5-4의 P-1~P-4를 `15` T1-3에 반영하여 실측
