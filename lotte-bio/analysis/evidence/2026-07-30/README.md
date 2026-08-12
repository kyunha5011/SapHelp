# 2026-07-30 ERP 연동 재검증

## H-1. ERP → DM 생산오더 수신 성공

- 증적: [`H-1-ERP-order-download-completed.png`](H-1-ERP-order-download-completed.png)
- 화면: SAP Digital Manufacturing `Integration Message Dashboard`
- 메시지 유형: `Order Download`
- 방향 / 상태: `Inbound` / **`Completed`**
- 메시지 번호: `2026073004150175702100`
- 식별자: `1710/1000020`
- 소스 / 타깃: `OM82I2A` / `DMCe`
- 생성 / 최종 갱신: 2026-07-30 13:15:01 / 13:15:09

## 판정

우리 ERP 테스트 테넌트에서 DM으로 생산오더가 정상 수신된 것을 확인했다. 따라서 2026-07-28~29 실사에서 확인한 `1710`의 과거 실패 메시지 52건은 **당시 이력**이며, 현재 ERP 연동 장애로 보지 않는다.

프로젝트 전용 플랜트는 **`LB01` (`LOTTE BIOLOGICS - Incheon Plant 1`)** 로 사용한다. 첨부 화면 상단에는 `LB01`이 선택되어 있으나, 완료 메시지 상세의 플랜트와 오더는 `1710/1000020`이다. 따라서 이 증적은 **테스트 테넌트의 생산오더 연동 경로**를 입증한다.

`LB01` 플랜트별 연동은 2026-07-31 ERP 자재 `B7F1/ERP001` 수신으로 추가 확인했다. → [`../2026-07-31/README.md`](../2026-07-31/README.md)
