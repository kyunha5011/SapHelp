# I-2. LB01 PP-PI 기능 가용성 확인

> 확인일: 2026-07-31
> 확인 출처: ERP 담당 사용자 확인

다음 4개 항목이 모두 가능한 것으로 확인됐다.

| # | 확인 항목 | 경로 | 결과 |
|---|---|---|---|
| 1 | 마스터 레시피 생성 | `C201` (Create Master Recipe) | ✅ 가능 |
| 2 | 프로세스 오더 생성 | `COR1` (Create Process Order) | ✅ 가능 |
| 3 | 프로세스 오더 유형(Order Type) | 오더유형 커스터마이징 | ✅ 존재 |
| 4 | 대상 플랜트 PP-PI | 플랜트별 설정 | ✅ 활성 |

## 판정

`LB01`에서 마스터 레시피와 Process Order 기능을 사용할 수 있는 전제가 확인됐다. ERP 설정 지시서 E-2의 **기능 가용성 확인**은 완료 처리한다.

다만 이 확인은 완전 신규 플랜트 `LB01`의 조직구조·저장위치·MRP·Process Order Type 종속값·Work Center·원가·입출고 설정이 모두 끝났다는 증적이 아니다. 해당 항목은 [`10A-시연-ERP-마스터설정.md`](../../../deliverables/10A-시연-ERP-마스터설정.md) §1의 `P-1~P-12`에서 별도로 실행·증적화한다.

Batch Level은 PP-PI와 별개의 E-3 항목이며, SAP Cloud ERP Public Edition의 Material Level 고정 제약으로 확인 완료했다. → [`I-3-public-cloud-batch-level.md`](I-3-public-cloud-batch-level.md)
