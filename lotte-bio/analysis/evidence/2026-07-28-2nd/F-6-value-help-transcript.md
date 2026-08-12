# F-6 Floor Stock 값 도움말 화면 기록

- 실사 시각: 2026-07-28
- 조회 플랜트/재고: `P_T_06` / `P_T_06IR4`
- Material: `SMD_1 / 1 / Surface Mount Device 01`
- Stock Origin: `DMC`
- Storage Location: `LC01`
- 저장 없이 모든 대화상자와 편집 화면을 `Cancel`로 종료함

## Order

- 필드 라벨: `Order`
- 접근성 도움말: `Value help available`
- 값 도움말 제목: `Select Order`
- 건수: `Items (18)`
- 컬럼: `Order`, `Material`, `Order Type`, `Planned Completion`, `Release Status`, `Execution Status`
- 예시: `ORDER_2404170004 / UPPER / Production / Partially Released / Active`
- 예시: `PIPE_20250519_001 / MAT_PIPE_ASSY / Production / Released / Not In Execution`

## Operation

- 필드 라벨: `Operation`
- 접근성 도움말: `Value help available`
- 값 도움말 제목: `Select Operation Activity`
- 건수: `Items (16)`
- 컬럼: `Operation Activity`, `Description`, `Status`
- 예시: `ACT_ASSEMBLE_PART / 조립 작업자 수행 / Releasable`
- 예시: `PCB_SMD_ASSEMBLY / PCB SMD Assembly / Releasable`
- 예시: `PMR / Preliminary Materials Review Operation / Releasable`

## 기타

- `Reserved`, `Reservation`, `Allocation` 라벨이나 별도 액션은 화면에서 확인되지 않음.
- 대상 플랜트 `1710`의 ERP 원천 재고 `1710IR1`에도 `Order`, `Operation` 입력란은 있으나 값 도움말 버튼은 없음.
- 화면 사실만으로 이 필드가 SAP 공식 문서의 “예약”과 동일한 트랜잭션인지 단정하지 않음.
