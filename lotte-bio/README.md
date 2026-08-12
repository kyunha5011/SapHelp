# 롯데바이오로직스 — SAP DM 프로젝트

> **상태: SAP 주관 MES 시연 미팅 준비 — 시연 「2026-08-21(금) 09:30~11:30」 확정, URS 구현 가능 범위 최대 시연, 커스터마이징 제한 없음.** 2026-08-10 기준.
> 기준 문서: **[deliverables/03-시연시나리오.md](deliverables/03-시연시나리오.md)** · 문서 지도: [deliverables/README.md](deliverables/README.md)

---

## 1. 이 건의 성격 — 제안이 아니라 **시연(데모)** 이다

롯데(이시원) → SAP(오준호 이사) 메일로 **MES 시연 미팅**이 요청되었고, URS 137건은 그 **배경 자료로 첨부**된 것이다. 우리의 실제 과제는 메일에 적힌 **확인 요청 4건**이다. 원문: [source/mail-롯데-시연미팅-확인요청.md](source/mail-롯데-시연미팅-확인요청.md)

| # | 롯데 확인 요청 | 관련 URS | 현재 판단 [문서 + 실측] |
|---|---|---|---|
| **①** | 각 **공정별 생산오더 기반**으로 MES 시연이 가능한지 | 009·010·033 | 🟢 **가능** — ERP 테스트 테넌트의 `Order Download` 완료 + 프로젝트 플랜트 `LB01`의 ERP 자재 수신 확인 |
| **②** | **완제품 배치번호 앞 7자리가 동일한** 공정반제품의 작업오더를 **한 번에 조회** | 040·041 (강조 항목) | 🟡 **표준 오브젝트 없음** — ERP 유무와 무관한 Gap. 오더 `Batch` 필드 + 커스텀 위젯으로 해결 |
| **③** | 생산오더 내 칭량 자재의 **Reservation 정보 기준 작업오더 생성** | 026 + 043 | 🟢 **표준 충족(A안)** — 별도 작업오더 생성 없이 오더 수신 시 Reservation 기반 컴포넌트가 **칭량 Phase 작업목록으로 자동 전개**(2026-08-04 A안 확정, `deliverables/04` §2). Reservation 필드 매핑 실측 필요 |
| **④** | 여러 칭량 작업오더를 **통합한 캠페인 단위 관리** | **URS에 없는 신규 요구** | 🟢 **Cloud 표준 유사 운영** — ERP `Capacity Scheduling Table` + DM `Resource Orchestration`으로 여러 Process Order를 일괄 순서화·배차·모니터링. **SAP 본사 확인(2026-08-10, 권희영): Cloud ERP는 Campaign 미지원 → Private Edition 전용. SAP가 Private 기반 별도 준비. 캠페인 정의 = "오더 묶어 셋업타임 지정 → 일정·원가 최적화"(C1 해석과 정합).** 롯데 ERP/Private Campaign 연동은 `deliverables/06-캠페인-연동-질의대응.md` |

**SAP(오영환 이사)가 제기했던 우려**: *"표준데모로 진행하려 했으나 추가 Plug-in 조합 POD와 Process Setup이 필요해 보인다. 동국 테넌트에 **PP-PI와 Batch 관리**가 세팅되어 있지 않을 수 있어 **표준 데모 활용 vs 동국 셋업** 판단이 필요하다"* (일정 조정 가능성 언급). 원문 [source/mail-SAP-오영환-시연환경-검토요청.md](source/mail-SAP-오영환-시연환경-검토요청.md) · 회신 의견 초안 **[deliverables/archive/회신-SAP-시연환경판단.md](deliverables/archive/회신-SAP-시연환경판단.md)**(2트랙 병행 제안 — 3차 실사·일정 변경으로 낡음, 재작성 필요). **2026-07-31 PP-PI 기능 가용성 4개 전제와 Batch Level 일치는 확인했다. 단, 완전 신규 플랜트 `LB01`의 조직·MRP·오더유형·원가 등 종속 설정은 `deliverables/10A-시연-ERP-마스터설정.md` §1에서 별도로 완료해야 한다. `OMCE`는 이 환경에 해당하지 않는다.**

**1차 실사 결과 (2026-07-28)**: S/4HANA **있음** · 오더 신규 생성 **가능** · **Recipe 신규 생성 가능**(공식문서는 import 경로를 중심으로 기술하나 **동일 문서에 recipe 생성·threshold 편집도 명시**되어 있으며, 실측으로 로컬 생성 확인 — **문서 기반 추정 정정**).
**실사 3차 + ERP 재검증 완료**(증적 56점). 핵심: 칭량 기능·오더/레시피 생성·용기 단위 관리는 **가능**, ERP 테스트 테넌트의 **`Order Download = Completed`** 와 프로젝트 플랜트 `LB01`의 **ERP 자재 `B7F1/ERP001` 수신**으로 연동 정상 확인, **PP-PI 기능 가용성 4개 전제 충족**, **ERP·DM Batch Level 모두 Material Level로 일치**, 롯데 ②는 **표준 화면 불가 확정 → 커스텀 위젯으로 해결**. `LB01` 신규 플랜트 종속 설정은 아직 실행 대상이다. 상세는 **[analysis/테넌트-실사-결과.md](analysis/테넌트-실사-결과.md)**.

| 항목 | 내용 | 상태 |
|---|---|---|
| 대상 업무 | **MES Phase 1 — 칭량관리 · 제조실적관리** (DS 원료의약품 제조) | ✅ URS로 확인 |
| 요구 규모 | **URS 137건**(11개 카테고리). 필수/선택 구분 없음 | ✅ 전수 추출 완료 |
| 규제 요건 | **21 CFR Part 11 + GAMP 5**(URS-023), 전 활동 Audit Trail, 전자서명 | ✅ URS로 확인 |
| 업무 흐름 | ERP 오더 수신 → 스케줄링(생산·칭량) → 칭량(저울 연동) → 인수인계 → 자재투입 → 실적등록 → 마감 → 제품입고 → ERP 반영 | ✅ URS로 확인 |
| **시연 환경** | 우리 DM 테넌트(TDD) + **S/4HANA 연동 정상** + `LB01` ERP 자재 수신 + **PP-PI 기능 가능** + **Batch Level 일치** | 🟡 **연동 전제 충족 / 신규 플랜트 종속 설정 필요** |
| 시연 미팅 일정 | **2026-08-21(금) 09:30~11:30 확정**(D-9) | ✅ 확정 |
| 시연 범위 | **URS 구현 가능 범위를 최대한 실물로 제시** | ✅ 확정 |
| 커스터마이징 | **제한 없음** | ✅ 확정 |
| 롯데 ERP 제품 | SAP 유력(Process order·Movement Type 용어) — 명시 없음 | ⬜ 본사업 시 확인 |
| 포지셔닝 | 구축 파트너 / 컨설팅 중 무엇인지 | ⬜ 미확인 |

**URS의 부가 성격**: 요구 목록이면서 **RFI를 겸한다.** Remarks에 *"제안 부탁드립니다 / best practice 확인 요청"* 이 **7건** 직접 적혀 있고 그중 3건은 글로벌 제약사 레퍼런스를 요구한다. 시연 미팅에서도 이 7건이 화제가 될 가능성이 높다.

**삼성 건과의 관계**: 업무 영역이 **완전히 다르다**(삼성=품질조직 현장 감사, 롯데=제조 실행). 공통은 바이오 GMP·Part 11·전자서명·Audit Trail·바코드 현장 입력뿐. 삼성의 **결론은 재사용 불가**, **방법론과 규제 대응 논리만** 재사용한다.

---

## 1-1. 문서 지도

**산출물은 [deliverables/README.md](deliverables/README.md) 에서 시작하십시오.** 번호 순서가 곧 읽는 순서입니다.

| 구분 | 문서 |
|---|---|
| **산출물** | `deliverables/` — **01** Fit-Gap 종합 · **02** 기능·프로세스 정의서 · **03** 시연 시나리오 · **04** 협의필요 · **05** 고객 답변 · **06** Campaign 연동 Q&A · **10·10A·11~13** 설정·구현 지시서(📤 담당자 배포용) |
| **분석·근거** | [analysis/urs.md](analysis/urs.md)(URS 137건 전수) · [analysis/테넌트-실사-결과.md](analysis/테넌트-실사-결과.md)(1~3차 실사 통합) |
| **증적·이력** | `analysis/evidence/`(실사 증적 56점) · `analysis/archive/`(실사 지시서) · `deliverables/archive/` |
| **원천** | `source/` — URS 엑셀 · 롯데 시연요청 메일 · SAP 검토요청 메일 · [롯데 생산/칭량 프로세스 회신 메일](source/mail-롯데-생산칭량프로세스-회신.md)(2026-08-10) |

**현재 상태**: 시연 **2026-08-21(금) 09:30~11:30** · Fit-Gap **Fit 74(54%) / Partial 54 / Gap 6**(2026-08-04 A안 반영) · 칭량 실행 모델 **A안 확정 — 생산오더 내 칭량 Phase, 별도 칭량오더 소멸**(캠페인 = C1 해석) · **2026-08-10 롯데 회신으로 "칭량오더 = 생산오더 하위 페이즈" 고객 확정 → B-2-9 해소** · Gap 6건 중 **4건은 POD 확장으로 해결**(명세 확정), 실질 미해결은 **URS-135 한 건**

---

## 2. 폴더 구조

| 폴더 | 용도 |
|---|---|
| `source/` | **고객·SAP 제공 원천 자료 — 수정 금지.** URS·RFP·현행 화면 캡처·메일 원문 등 |
| `analysis/` | 우리가 생성한 분석·근거. 요구 추출, Fit-Gap, 오브젝트 매핑, 사실확인 노트 |
| `deliverables/` | 최종 산출물. 제안서·실행계획·보고 문서·개발명세 |

---

## 3. 공통 SAP 자료

SAP 공식 문서·SAP Note DB는 **이 폴더에 복사하지 않는다.** 저장소 루트의 공용 자료를 인용한다.

- `docs/` — SAP Help 로컬 덤프 (1차 출처)
- `export/` — 위의 PDF 변환본
- `data/sap_notes.db` — 사내 SAP Note DB
- `scripts/` — 수집 스크립트

경로는 **저장소 루트 기준**으로 표기한다(이 폴더 기준 `../../docs/…`). 자세한 규칙은
[저장소 README](../../README.md) 참조.

---

## 4. 참고 — 선행 프로젝트

[projects/samsung-bio/](../samsung-bio/README.md) 의 산출물이 동종 업무(바이오 제조 품질감사)의
선례다. 다음은 재사용 가치가 높다. **단, 요구·판정은 고객마다 다르므로 결론을 그대로 옮기지 않는다.**

| 재사용 후보 | 위치 |
|---|---|
| URS × SAP DM Fit-Gap 판정 방법론 | `projects/samsung-bio/analysis/urs-sapdm-fitgap.md` |
| 도메인 오브젝트 ↔ DM 오브젝트 매핑 사전 | `projects/samsung-bio/analysis/오브젝트매핑-sapdm.md` |
| SAP 공식문서 정독 결과 10건 (테넌트·품질·POD·QIR·Insights 등) | `projects/samsung-bio/analysis/dm-setup/` |
| BTP 구독 항목·본사업 공수 산정 틀 | `projects/samsung-bio/보고-BTP구독-본사업공수.md` |
| BTP-CAP 개발명세·구현 가이드 세트 | `projects/samsung-bio/BTP-개발명세/`, `BTP-튜토리얼/` |

---

## 5. 다음 할 일

- [x] 고객 요구 자료 입수 → `source/MES URS_Draft_v1.0_IT 송부.xlsx`
- [x] 요구 전수 추출 → `analysis/urs.md` (137건)
- [x] **업체 회신 요구 7건 답변 초안** → `deliverables/05-고객제안요청-답변초안.md`
- [x] 확인 필요 항목을 고객 질의서로 정리 → `deliverables/archive/질의서-고객확인-1차.md` (34건, P0 8 / P1 18 / P2 8)
- [x] 시연 요청 메일 원천 보존 → `source/mail-롯데-시연미팅-확인요청.md`
- [x] **생산/칭량 프로세스 회신 메일 원천 보존**(2026-08-10 안하진) → `source/mail-롯데-생산칭량프로세스-회신.md`

### 지금 (시연 준비)

- [x] **시연 일정 확정 — 2026-08-21(금) 09:30~11:30 MES 미팅콜**(2026-08-10 안하진 회신)
- [x] **칭량오더 = 생산오더 하위 페이즈, 고객 확정**(2026-08-10 Q5) → `04` §2.3 재판정 조건 **B-2-9 해소**
- [ ] **캠페인 Private 준비 SAP 분담 조율** — SAP 권희영이 Private 기반 시스템 준비 예정. PoC 캠페인 시연 담당·환경 분담 확인 → `deliverables/06-캠페인-연동-질의대응.md`
- [ ] **시연 기대사항 반영** — "URS 기반 기능 시연 + Data I/F 방식 확인 + 실제 시스템 기준"(Q4). Phase1 범위에 생산창고 관리·자재가용점검 명시(Q3) → `deliverables/03-시연시나리오.md`

- [x] 1차 실사 4항목 — S/4HANA 있음 · 오더 생성 가능 · Recipe 생성 가능
- [x] SAP 회신 의견 정리 → `deliverables/archive/회신-SAP-시연환경판단.md` (2트랙 병행 제안)
- [x] `Weighing Relevant` 편집 가능 확인(2-3) — 화면 캡처 검증
- [x] 1차 실사 위임 수행(Codex) → 증적 18장 `analysis/evidence/2026-07-28/`
- [x] 2차 실사 수행 → 플랜트 21개 확인, 당시 조사 플랜트 `1710`(Process Plant POC), 증적 15점
- [x] 3차 실사 수행 → 당시 ERP 실패 이력 52건 · DKS 앱 BTP 부재 확인, 증적 19점
- [x] **ERP 연동 재검증** → `Order Download` **Completed**, 과거 실패 판정 종료. 증적 `analysis/evidence/2026-07-30/`
- [x] 프로젝트 전용 플랜트 **`LB01` (`LOTTE BIOLOGICS - Incheon Plant 1`)** 사용 결정
- [x] **`LB01` ERP 자재 연동 검증** → `B7F1/ERP001`, `Releasable`. 증적 `analysis/evidence/2026-07-31/`
- [x] **`LB01` PP-PI 기능 가용성 확인** → `C201`·`COR1` 가능, Process Order Type 존재, 플랜트 PP-PI 활성
- [ ] **`LB01` 신규 플랜트 종속 설정** → `deliverables/10A-시연-ERP-마스터설정.md` §1 `P-1~P-12`
- [x] DKS 플러그인 소스 **미보유 확정** → 신규 개발로 전환 → `deliverables/13-구현지시-DM확장.md`
- [x] P-1 `Manage PODs 2.0` **보유 확인** → A안 전제 충족
- [x] **시연 일정 변경 — 「8월 초 → 8월 말」**(7/29 연기) → **위젯 개발 재포함**, 설계안 전환 철회 → `deliverables/13-구현지시-DM확장.md`
- [x] 롯데 ② 커스텀 조회화면 방식 확정 — **표준 화면 불가 확정** → POD 2.0 위젯 `OrderGroupList` **명세 확정**
- [x] **롯데 ④ 캠페인 시연 방향 확정** — Cloud ERP `Capacity Scheduling Table` + DM `Resource Orchestration`, 롯데 ERP/Private 연동은 `deliverables/06` Q&A로 분리
- [x] 시연 시나리오 작성(8장면) → `deliverables/03-시연시나리오.md`
- [x] ~~ERP 연동 5월 실패 원인 확인~~ → 현재 `Order Download` 정상 완료로 **연동 이슈 종료**
- [ ] ⭐⭐ **시연 데이터 구축** — ERP 측 `deliverables/10A-시연-ERP-마스터설정.md`(자재·BOM·레시피·생산버전·배치 `2508001`·오더 통합표) · DM 측 `deliverables/12-설정지시-DM.md` D-1~D-14
- [ ] ⭐ **커스텀 위젯·액션 개발** → `deliverables/13-구현지시-DM확장.md`
- [ ] **Cloud 캠페인 유사 운영 세팅·실사** — ERP `10A` §3-1 + DM `12` D-6A
- [x] **롯데 ERP/Private Campaign 연동 예상 질문 대응 문서** → `deliverables/06-캠페인-연동-질의대응.md`
- [x] ~~PP-PI 기능 가용성 확인~~ → 4개 항목 모두 가능 확인
- [x] ~~`OMCE` 배치레벨 확인~~ → Public Edition은 **Material Level 고정**, DM도 Material Level로 일치. `OMCE` 해당 없음
- [ ] 저울 mock 경로 재현(`INDICATOR_PY_MOCK` 참고) → `deliverables/12-설정지시-DM.md` D-7
- [ ] **리허설 1회 이상**(시연 마지막 주) → `deliverables/03-시연시나리오.md` §7

### 이후 (본사업·제안 전환 시)

- [ ] 질의서 발송 — 발송 전 `내부메모` 블록 8개 전량 삭제. **시연 단계에서는 blocker 아님**
- [ ] Fit-Gap 판정 (137건 매트릭스)
- [ ] 답변 초안의 [추정] 3건 실측 반영
- [ ] 포지셔닝·제안 방향 결정
