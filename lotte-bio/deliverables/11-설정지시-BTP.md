# 설정 지시서 — SAP BTP

| 항목 | 내용 |
|---|---|
| 대상 | BTP 담당 |
| 작성일 | 2026-07-29 |
| 상태 기준일 | 2026-07-31 |
| 목적 | 롯데 MES 시연에 필요한 확장 권한, 구 자산 정리, 전자서명 선행 구성을 완료한다. |
| 관련 문서 | `02-기능프로세스-정의서.md` |

ERP 연동 Destination 이슈는 종료되었다. 이 문서에서 수행할 작업은 B-2 확장 업로드 권한, B-3 구 자산 정리, B-4 전자서명 선행 구성이다.

---

## 0. 대상 환경과 작업 범위

### 대상 환경

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 서브도메인 | `cloud-platform-integration-partner-p300005-qhzagpq9` | 필수 | 실행 URL에서 확인한다. |
| 코크핏 표시명 | `DM - Cloud Platform Integration Partner - p300006` | 확인 | 표시명의 번호와 서브도메인 번호가 다르므로 실행 URL을 기준으로 환경을 식별한다. |
| 리전 | `us20` | 필수 | BTP 코크핏에서 확인한다. |
| CF Space | `DM-TEST` | 필수 | 앱 24개가 모두 `Started` 상태인지 확인한다. |
| HTML5 Applications | 0개 | 현황 | B-3의 구 자산 판정에 사용한다. |
| Destination | 19개 | 현황 | B-3에서 각 Destination의 전체 `Name`과 `URL`을 확인한다. |

### 작업 현황

| 작업 | 현재 판정 | 후속 조치 |
|---|---|---|
| B-1 ERP 연동 경로 | 완료 | 기존 Destination과 Integration Suite 구성을 유지한다. |
| B-2 확장 업로드·배포 권한 | 미완료 | POD 2.0 확장 생성 권한과 POD 1.0 확장의 CF HTML5 배포·`Manage Service Registry` 등록 권한을 확인한다. |
| B-3 구 커스텀 앱 자산 정리 | 미완료 | 잔여 Destination을 전수 확인하고 `LB01` 시연 동선에서 구 참조를 제거한다. |
| B-4 전자서명 선행 구성 | 미완료 | 역할, OIDC 애플리케이션, 전용 HTTP Destination을 구성한다. |

---

## B-1. ERP 연동 경로

### 목적과 현재 판정

ERP 테스트 테넌트에서 DM으로 전송한 생산오더가 2026-07-30 정상 처리되었고, 프로젝트 플랜트 `LB01`에는 2026-07-31 ERP 자재가 수신되었다. 따라서 연결 경로와 `LB01` 플랜트·자재 매핑은 완료로 판정한다. `LB01` Process Order 다운로드만 시연 데이터 구축 단계에서 추가 확인한다.

### 확인 결과

| 항목 | 확인값 | 판정 또는 확인 방법 |
|---|---|---|
| 메시지 | `Order Download` | DM `Integration Message Dashboard`에서 확인한다. |
| 방향 / 상태 | `Inbound` / `Completed` | 정상 처리 기준이다. |
| 메시지 번호 | `2026073004150175702100` | 신규 실패 메시지 비교 기준으로 사용한다. |
| 식별자 | `1710/1000020` | 정상 오더 식별자이다. |
| 처리 시간 | 8초 | 정상 처리 기록이다. |
| 메시지 플랜트 | `1710` (`Process Plant POC`) | ERP→DM 연결 경로를 입증한다. |
| 프로젝트 플랜트 | `LB01` (`LOTTE BIOLOGICS - Incheon Plant 1`) | ERP 자재 수신 완료, Process Order 다운로드 미확인이다. |
| `LB01` 수신 자재 | `B7F1/ERP001`, `Releasable` | 플랜트·자재 매핑의 완료 증거이다. |
| 증적 | `analysis/evidence/2026-07-30/H-1-ERP-order-download-completed.png`<br>`analysis/evidence/2026-07-31/I-1-LB01-ERP-material-B7F1.png` | 증적 파일을 보존한다. |

### 처리 및 예외 기준

- 기존 ERP Destination과 Integration Suite 구성을 재생성하거나 변경하지 않는다.
- `LB01` Process Order 다운로드는 시연 데이터 구축 시 확인한다. 확인 절차는 `02-기능프로세스-정의서.md` §9의 확인 4와 `12-설정지시-DM.md` D-14를 따른다.
- 신규 메시지가 실패하면 정상 메시지 `2026073004150175702100`과 업무 데이터를 비교하고 별도 회귀 이슈로 기록한다.

### 완료 기준

- `Order Download = Completed`와 `B7F1/ERP001 = Releasable` 증적이 유지된다.
- 기존 연동 구성을 변경하지 않는다.

---

## B-2. 확장 업로드·배포 권한

### 목적

표준 기능으로 충족되지 않는 URS-040·041·137은 POD 2.0 커스텀 확장(W1)으로, URS-076은 칭량 POD(POD 1.0)의 플러그인 확장(A1)으로 구현한다(`README.md` §3 D-4, `13-구현지시-DM확장.md`). W1 확장 파일은 BTP에 배포하지 않고 DM에 ZIP으로 직접 업로드한다. 반면 A1은 SAPUI5 확장을 **BTP CF에 HTML5 앱으로 배포하고 `Manage Service Registry`에 등록**해야 하므로(`13` §6-B), BTP 담당은 개발 계정 권한과 CF 배포 경로를 함께 준비한다.

### 선행조건

- 대상 개발 계정이 확정되어 있어야 한다.
- DM Fiori Launchpad와 `Manage PODs 2.0`에 접근할 수 있어야 한다.
- A1 배포용 CF Space(`DM-TEST`) 접근 권한이 있어야 한다.

### 권한과 확인 방법

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| W1 확장 업로드 권한 | DM 관리자 역할 | 필수 | `Manage PODs 2.0` → `Extensions` 탭에서 `Create` 버튼이 표시되는지 확인한다. |
| POD 편집 권한 | POD Designer·`Manage PODs 2.0` 편집 가능 | 필수 | POD 구성과 플러그인 배치가 가능한지 확인한다. |
| W1 업로드 경로 | `Manage PODs 2.0` → `Extensions` → `Create` → ZIP 업로드 | 확인 | `docs/sap-digital-manufacturing-pod-2/189-packaging-and-uploading-custom-plugins.md`를 따른다. |
| A1 CF 배포 권한 | 서브계정 `DM-TEST` Space의 배포 권한(Space Developer) | 필수 | 개발 계정으로 MTA `html5` 모듈 배포가 가능한지 확인한다(`13` §6-B, 샘플 `sap-samples/dm-coreplugin-extensions/mta.yaml`). |
| A1 등록 권한 | `Manage Service Registry` 등록 가능 | 필수 | 확장 등록 후 POD Designer가 확장을 인식하는지 확인한다(`docs/sap-digital-manufacturing-pod-1/033-configuring-plugin-extensions.md`). |
| A1 CORS 구성 | HTML5 앱의 DM 호스트 허용 헤더 | 필수 | 샘플 `mta.yaml`의 CORS 구성을 준용한다. |

### 완료 기준

- 개발 담당자가 `Extensions` 탭에서 W1 확장을 생성할 수 있다.
- POD Designer에서 플러그인을 배치하고 저장할 수 있다.
- 개발 담당자가 `DM-TEST` Space에 HTML5 앱을 배포하고 `Manage Service Registry`에 등록할 수 있다(A1 최소 확장 배포 실측 — `15` T1-6 (c) 연계).

---

## B-3. 구 커스텀 앱 자산 정리

### 목적과 현재 전제

DM Launchpad에는 과거 DKS 커스텀 POD 앱 5종이 남아 있지만 BTP에서 실행 자산은 확인되지 않았다. 소스는 보유하지 않으므로 복구하지 않고 신규 개발한다. BTP 담당은 잔여 Destination을 전수 확인하고 `LB01` 시연 동선에서 구 플러그인 참조가 노출되지 않도록 정리한다.

대상 앱은 `DKS - Resource Dispatching`, `Shop Stock 상세`, `Shop Order 관리`, `공정·레시피 관리`, `Shop Stock 관리`이다.

### 현재 확인 결과

| 항목 | 확인값 | 판정 또는 미결 |
|---|---|---|
| HTML5 Applications | 0개 | 실행 자산 없음 |
| CF `DM-TEST` 앱의 `dksdmkjj` 검색 | 0/24 | 관련 CF 앱 없음 |
| Destination의 DKS 검색 | 화면 표시명 기준 없음 | 이름이 말줄임 표시되어 전수 확인은 미완료 |
| 관찰 오류 | `Plugin dksdmkjj.ext.viewplugins.exampleViewPlugin is not available` | `P_SECT` 플랜트의 `FLOOR-STOCK` POD에서 관찰됨 |

### 정리 작업

| 항목 | 등록값 또는 처리 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 잔여 리소스 확인 | Destination 19건의 전체 `Name`과 `URL` | 필수 | BTP 코크핏 → `Connectivity` → `Destinations`에서 각 항목을 열고 `dks`, `dksdmkjj` 포함 여부를 확인한다. |
| 복구 방침 | 복구하지 않고 신규 개발 | 필수 | 소스 미보유 결정에 따른다. |
| `LB01` 시연 환경 | `FLOOR-STOCK` 및 DKS POD 참조 없음 | 필수 | `LB01` Launchpad와 POD 목록에서 구 참조가 없는지 확인한다. |
| 제외 플랜트 | `P_SECT` | 필수 | 플러그인 오류가 관찰된 플랜트이므로 시연 동선에서 제외한다. |

### 완료 기준

- Destination 19건의 확인 결과를 기록한다.
- `LB01` POD 실행 시 구 DKS 플러그인 오류가 없고, 확인 화면 캡처 1점을 확보한다.

---

## B-4. 전자서명 선행 구성

### 목적

시연 장면 4의 이중 전자서명과 장면 6의 배타 통제 예외 승인을 실행할 수 있도록 인증 기반 구성을 준비한다. 사유 코드만 등록해서는 전자서명이 동작하지 않는다.

### 선행조건과 등록값

| 항목 | 등록값 | 필수 여부 | 설명 또는 확인 방법 |
|---|---|---|---|
| 서명 역할 | `Electronic_Signature_Sign` | 필수 | 서명 사용자에게 역할을 부여하고 DM 담당과 확인한다. |
| 서명자 계정 | SAP IAS에서 직접 관리되는 계정 | 필수 | IAS와 연동된 사내 IdP 계정은 사용할 수 없다. `docs/sap-digital-manufacturing-pod-1/062-configure-integration-of-electronic-signature.md`를 확인한다. |
| OpenID Connect 애플리케이션 | 전자서명용 OIDC 애플리케이션 | 필수 | `docs/sap-digital-manufacturing-pod-1/063-creating-openid-connect-application.md` 절차를 따른다. |
| HTTP Destination | 전자서명 전용 Destination | 필수 | `docs/sap-digital-manufacturing-pod-1/064-finding-url-for-electronic-signature-plugin-destination-configuration.md`에서 URL을 확인한 후 `docs/sap-digital-manufacturing-pod-1/065-creating-http-destination-for-electronic-signature-7709496e683f44d9a240072202053d53.md` 순서로 생성한다. |
| DM 사유 코드 | `WEIGH_PERFORM`, `WEIGH_VERIFY`, `WEIGH_EXCEPTION` | 후속 | DM 담당이 `12-설정지시-DM.md` D-9에 따라 등록한다. |

근거는 `docs/sap-digital-manufacturing-pod-1/061-electronic-signature.md`이다.

`WEIGH_PERFORM`, `WEIGH_VERIFY`, `WEIGH_EXCEPTION`은 시연용 사유 코드이다. 기존 SOP의 사유 명칭과 표시명 일치 여부는 `04-협의필요사항.md` §3에 따라 롯데와 협의하며, BTP 구성 완료로 확정 처리하지 않는다.

### 확인 방법

1. IAS 직접 관리 계정으로 POD에 로그인한다.
2. 전자서명 플러그인에서 서명 사유를 선택하고 자격증명을 제출한다.
3. 서명 성공 기록에 사용자, 플랜트, 시간이 남는지 확인한다.

### 실패 처리

- 사내 IdP 계정으로 실패하면 OIDC나 Destination을 재생성하기 전에 IAS 직접 관리 계정인지 확인한다.
- Destination 연결 실패 시 `064`에서 확인한 URL과 `065`의 설정값을 다시 대조한다.

### 완료 기준

- POD에서 전자서명이 1회 이상 성공한다.

---

## 완료 체크리스트

| 작업 | 상태 | 완료 기준 | 증적 또는 비고 |
|---|---|---|---|
| B-1 ERP→DM 연동 | 완료 | `Order Download = Completed`, `LB01` ERP 자재 수신 | 기존 구성 유지 |
| B-2 확장 업로드·배포 권한 | 미완료 | `Extensions`에서 생성 가능 + CF HTML5 배포·`Manage Service Registry` 등록 가능 | 작업 후 입력 |
| B-3 구 DKS 자산 정리 | 미완료 | Destination 전수 확인, `LB01` 오류 없음 | 화면 캡처 1점 |
| B-4 전자서명 구성 | 미완료 | OIDC·HTTP Destination 구성 후 실제 서명 성공 | `12-설정지시-DM.md` D-9 연계 |

## 제외 범위

| 항목 | 제외 사유 |
|---|---|
| W1 확장의 BTP 배포 | POD 2.0 확장(W1)은 DM에 ZIP으로 업로드하므로 CF·HTML5 배포가 필요하지 않다. 단, POD 1.0 확장(A1)의 CF HTML5 배포는 B-2 범위에 포함한다. |
| 확장용 Destination 생성 | 확장 API는 DM 내부 MDO OData·실행계 API를 사용한다. 단, B-4의 전자서명 전용 HTTP Destination은 필요하다. |
| EWM 연동 | Phase 1 범위 밖이며 A-3 결정에 따라 Cross-Order Staging은 시연하지 않는다. |
