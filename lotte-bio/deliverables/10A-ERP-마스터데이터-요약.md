# 10A 시연 ERP 마스터데이터 요약

| 항목 | 내용 |
|---|---|
| 원본 문서 | `10A-시연-ERP-마스터설정.md` |
| 프로젝트 플랜트 | `LB01` |
| 작성일 | 2026-08-05 |

---

## 1. 생성 순서

```text
① 플랜트 사전 설정 (P-1~P-12)
  → ② Work Center (3건)
    → ③ 자재마스터 (6건)
      → ④ BOM (4건)
        → ⑤ 마스터 레시피 (4건)
          → ⑥ 생산버전 (4건)
            → ⑦ 배치 + 초기 재고 (6+2건)
              → ⑧ Process Order (4건)
                → ⑨ DM 배포·검증
```

---

## 2. 플랜트 사전 설정 — 12항목

| # | 항목 | 처리 | 확인 경로 | 상태 |
|---|---|---|---|---|
| P-1 | Plant `LB01` + Company Code | 신규/할당 | CBC → Organizational Structure | 미완료 |
| P-2 | Storage Location | 신규 | CBC → `LB01` Storage Location | 미완료 |
| P-3 | Purchasing Organization | 할당 | CBC → `LB01` Relations | 미완료 |
| P-4 | Plant 기본정보 (주소·달력·시간대) | 신규/확인 | CBC 조직구조 + 구성 환경 | 미완료 |
| P-5 | Process Manufacturing Scope (BJ8) | 확인 | CBC → Define Scope → BJ8 | 미완료 |
| P-6 | MRP 플랜트 파라미터 | 신규/복사 | Define Plant Parameters Overview | 미완료 |
| P-7 | MRP Controller | 신규/할당 | Define MRP Controllers + F4796 | 미완료 |
| P-8 | Production Supervisor | 신규/할당 | F1602 → MRP/Work Scheduling | 미완료 |
| P-9 | Process Order Type 종속 파라미터 | 할당 | 구성 액티비티 102810 | 미완료 |
| P-10 | Control Key·Standard Value Key·Capacity | 재사용/할당 | Define Control Key 등 | 미완료 |
| P-11 | 평가·원가·입출고 | 할당/실행확인 | Product Master Accounting + MIGO | 미완료 |
| P-12 | ERP→DM 배포 검증 | 부분 확인 | DM Integration Message Dashboard | 부분 완료 |

---

## 3. Work Center / Resource — 3건

| 코드 | 설명 | Plant | 용도 | 필수 여부 | 상태 |
|---|---|---|---|---|---|
| `LBWGH01` | Lotte Weighing Room 1 | `LB01` | 칭량 Phase 배정 (O-1~O-3) | 필수 | 미완료 |
| `LBWGH02` | Lotte Weighing Room 2 | `LB01` | 대체 칭량실 시연 | 필수 | 미완료 |
| `LBPRD01` | Lotte Production Room 1 | `LB01` | 생산 Phase 배정 | 필수 | 미완료 |

필수 종속값: Cost Center, Control Key, Capacity Category, Standard Value Key

---

## 4. 자재마스터 — 6건

| 코드 | 설명 | 자재유형 | 역할 | 조달유형 | 기본 배치 | 필수 여부 | 상태 |
|---|---|---|---|---|---|---|---|
| `LTB-RM-01` | Lotte Raw Material 01 | ROH | 원자재 1 (칭량 대상) | External (F) | `RM01-L001` | 필수 | 미완료 |
| `LTB-RM-02` | Lotte Raw Material 02 | ROH | 원자재 2 (칭량 대상) | External (F) | `RM02-L001` | 필수 | 미완료 |
| `LTB-SF-A` | Lotte Semifinished A | HALB | 공정 반제품 A | In-house (E) | `2508001` | 필수 | 미완료 |
| `LTB-SF-B` | Lotte Semifinished B | HALB | 공정 반제품 B | In-house (E) | `2508001` | 필수 | 미완료 |
| `LTB-SF-C` | Lotte Semifinished C | HALB | 공정 반제품 C | In-house (E) | `2508001` | 필수 | 미완료 |
| `LTB-FG-D` | Lotte Finished Product D | FERT | 최종 제품 | In-house (E) | `2508001` | 필수 | 미완료 |

### 전 자재 공통 필드

| 항목 | 등록값 |
|---|---|
| Plant | `LB01` |
| Base UoM | `KG` |
| Batch Management | `Yes` |
| Batch Level | `Material Level` |
| Total Shelf Life | `365`일 |
| Min Remaining Shelf Life | `30`일 |
| 상태 | Released / Active |

---

## 5. BOM — 4건

| 헤더 자재 | 기준수량 | 컴포넌트 | 컴포넌트 수량 | DM 허용오차 | 상태 |
|---|---|---|---|---|---|
| `LTB-SF-A` | 15.500 KG | `LTB-RM-01` | 12.500 KG | ±2% | 미완료 |
| `LTB-SF-A` | 15.500 KG | `LTB-RM-02` | 3.000 KG | ±1% | 미완료 |
| `LTB-SF-B` | 15.500 KG | `LTB-RM-01` | 12.500 KG | ±2% | 미완료 |
| `LTB-SF-B` | 15.500 KG | `LTB-RM-02` | 3.000 KG | ±1% | 미완료 |
| `LTB-SF-C` | 15.500 KG | `LTB-RM-01` | 12.500 KG | ±2% | 미완료 |
| `LTB-SF-C` | 15.500 KG | `LTB-RM-02` | 3.000 KG | ±1% | 미완료 |
| `LTB-FG-D` | 30.000 KG | `LTB-SF-A` | 10.000 KG | — | 미완료 |
| `LTB-FG-D` | 30.000 KG | `LTB-SF-B` | 10.000 KG | — | 미완료 |
| `LTB-FG-D` | 30.000 KG | `LTB-SF-C` | 10.000 KG | — | 미완료 |

공통: Plant `LB01`, BOM Usage `Production`, Alternative `01`

---

## 6. 마스터 레시피 — 4건

| 레시피 | 헤더 자재 | Phase | Work Center | Weighing Relevant | Auto GR | 상태 |
|---|---|---|---|---|---|---|
| `R-PROD-A` | `LTB-SF-A` | 0010 WEIGH → 0020 DISPENSE → 0030 PROCESS | WEIGH=`LBWGH01`, 나머지=`LBPRD01` | WEIGH만 Yes | No | 미완료 |
| `R-PROD-B` | `LTB-SF-B` | 0010 WEIGH → 0020 DISPENSE → 0030 PROCESS | WEIGH=`LBWGH01`, 나머지=`LBPRD01` | WEIGH만 Yes | No | 미완료 |
| `R-PROD-C` | `LTB-SF-C` | 0010 WEIGH → 0020 DISPENSE → 0030 PROCESS | WEIGH=`LBWGH01`, 나머지=`LBPRD01` | WEIGH만 Yes | No | 미완료 |
| `R-FG-D` | `LTB-FG-D` | 0010 CHARGE → 0020 COMPLETE | `LBPRD01` | No | No | 미완료 |

### Phase별 역할

| Phase | 역할 | 컴포넌트 할당 |
|---|---|---|
| `WEIGH` | 칭량 (소비 전기 없음) | 컴포넌트 없음 (리허설 실측) |
| `DISPENSE` | 자재투입·소비 전기 | 원자재 BOM 컴포넌트 할당 |
| `PROCESS` | 실적확정 | — |
| `CHARGE` | 반제품 투입 | 반제품 A·B·C |
| `COMPLETE` | 제품 실적·GR | — |

---

## 7. 생산버전 — 4건

| 자재 | 버전 | BOM Alternative | 레시피 | Production Line | 상태 |
|---|---|---|---|---|---|
| `LTB-SF-A` | `P001` | 01 | `R-PROD-A` | `LBPRD01` (권고) | 미완료 |
| `LTB-SF-B` | `P001` | 01 | `R-PROD-B` | `LBPRD01` (권고) | 미완료 |
| `LTB-SF-C` | `P001` | 01 | `R-PROD-C` | `LBPRD01` (권고) | 미완료 |
| `LTB-FG-D` | `F001` | 01 | `R-FG-D` | `LBPRD01` (권고) | 미완료 |

---

## 8. 배치 + 초기 재고

### 배치 — 6건

| 자재 | 배치번호 | 초기 재고 | 이동유형 | 상태 |
|---|---|---|---|---|
| `LTB-RM-01` | `RM01-L001` | 100.000 KG | `561` | 미완료 |
| `LTB-RM-02` | `RM02-L001` | 100.000 KG | `561` | 미완료 |
| `LTB-SF-A` | `2508001` | 0 (오더/GR 시 생성) | — | 미완료 |
| `LTB-SF-B` | `2508001` | 0 (오더/GR 시 생성) | — | 미완료 |
| `LTB-SF-C` | `2508001` | 0 (오더/GR 시 생성) | — | 미완료 |
| `LTB-FG-D` | `2508001` | 0 (오더/GR 시 생성) | — | 미완료 |

---

## 9. Process Order — 4건

| ID | 설명 | 헤더 자재 | 생산버전 | 계획수량 | 헤더 배치 | 상태 목표 | Work Center | 상태 |
|---|---|---|---|---|---|---|---|---|
| O-1 | 반제품 A 생산 | `LTB-SF-A` | `P001` | 15.500 KG | `2508001` | Released | 칭량 `LBWGH01` / 생산 `LBPRD01` | 미완료 |
| O-2 | 반제품 B 생산 | `LTB-SF-B` | `P001` | 15.500 KG | `2508001` | Released | 칭량 `LBWGH01` / 생산 `LBPRD01` | 미완료 |
| O-3 | 반제품 C 생산 | `LTB-SF-C` | `P001` | 15.500 KG | `2508001` | Released | 칭량 `LBWGH01` / 생산 `LBPRD01` | 미완료 |
| O-4 | 제품 D 생산 | `LTB-FG-D` | `F001` | 30.000 KG | `2508001` | Released | `LBPRD01` | 미완료 |

---

## 10. DM 배포 검증 순서

| 순서 | 배포 대상 | DM 확인 화면 | 합격 기준 |
|---|---|---|---|
| 1 | 자재 6종 | Manage Materials | `LB01`, 6종, Releasable, Batch Managed |
| 2 | BOM 4건 | Manage BOMs | 헤더·컴포넌트·기준수량 일치 |
| 3 | 레시피 4건 | Manage Recipes | Phase·Work Center·BOM 연결 |
| 4 | 칭량 Phase | Phase Details | WEIGH Phase `Weighing Relevant = Yes` |
| 5 | 허용오차 | Material Consumption | RM1 ±2%, RM2 ±1% |
| 6 | 원자재 재고 | Manage Floor Stocks | 원자재 2종 사용가능 수량 |
| 7 | Process Order 4건 | Manage Orders | 헤더 자재·상태·Batch = 2508001 |
| 8 | Reservation | Order 상세 Planned BOM | 자재·수량·저장위치 식별 |

---

## 11. 수량 요약

| 마스터 종류 | 건수 |
|---|---|
| 플랜트 사전 설정 | 12항목 |
| Work Center | 3 |
| 자재 | 6 |
| BOM | 4 |
| 마스터 레시피 | 4 |
| 생산버전 | 4 |
| 배치 | 6 |
| 초기 재고 | 2 |
| Process Order | 4 |
| **합계** | **33건 + 사전설정 12항목** |
