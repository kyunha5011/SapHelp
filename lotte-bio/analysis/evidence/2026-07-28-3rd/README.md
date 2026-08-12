# SAP DM 테넌트 3차 실사 증빙 인덱스

- 수행일: 2026-07-29 (Asia/Seoul)
- 수행 방식: SAP DM 및 BTP 코크핏 로그인 세션에서 조회 전용 확인
- 변경 여부: Save·Publish·Delete·Disconnect 등 변경 작업 없음
- 기준 문서: [`실사-실행지시서-3차.md`](../../archive/실사-실행지시서-3차.md)

## G-1 ERP 연동

- [`G-1-1710-integration-messages.png`](G-1-1710-integration-messages.png): Plant 1710 Integration Message Dashboard
- [`G-1-1710-all-failed.png`](G-1-1710-all-failed.png): 전체 52건의 상태 확인
- [`G-1b-T200-integration.png`](G-1b-T200-integration.png): T200 Integration 설정 비교

화면 행을 전체 확인한 집계는 Classification Download 45, Master Recipe Download 3, Material Download 3, Master Routing Download 1이며 52건 모두 Failed였다. 최신 행은 2026-05-18 18:06:13 생성의 Master Recipe Download(`1710/SG24`)였다.

## G-2 DKS 플러그인

- [`G-2-BTP-CF-DKS-no-results.png`](G-2-BTP-CF-DKS-no-results.png): Cloud Foundry 앱 24개 중 DKS 검색 0건
- [`G-2-BTP-destinations.png`](G-2-BTP-destinations.png): Destination 19개 목록
- [`G-2-FLOOR-STOCK-plugin-error.png`](G-2-FLOOR-STOCK-plugin-error.png): FLOOR-STOCK의 `dksdmkjj.ext.viewplugins.exampleViewPlugin` 로드 오류

## G-3 허용오차

- [`G-3-PRCS_T-phase-material-consumption-zero.png`](G-3-PRCS_T-phase-material-consumption-zero.png): PRCS_T Phase의 Material Consumption 0건

## G-4 시연 데이터

- 1710 오더 1000000: [`Planned BOM`](G-4-1710-planned-bom.png) · [`Planned Phases`](G-4-1710-planned-phases.png) · [`SFCs`](G-4-1710-sfcs.png)
- PRCS_T 오더 JUICE3: [`Planned BOM`](G-4-PRCS_T-JUICE3-planned-bom.png) · [`Planned Phases`](G-4-PRCS_T-JUICE3-planned-phases.png) · [`SFCs 로딩 화면`](G-4-PRCS_T-JUICE3-sfcs.png)

JUICE3의 SFC 탭은 첫 로딩 화면에서 `No data`와 진행 표시가 나타난 뒤 `SFCs (1)`로 갱신됐다. 최종 표시 행은 `PRCS_ORD_000002`, 최초/현재 수량 5.000 KG, Phase `PHASE-WASH`, 생성 2024-07-03 11:49:50이었다.

## G-5 칭량 POD

- [`G-5-T200-order-pod-material-consumption-toolbox.png`](G-5-T200-order-pod-material-consumption-toolbox.png): T200 `ORDER_POD_PRC`의 Details 구성과 Toolbox의 Material Consumption

## G-6 자산 연결

- [`G-6-asset-connectivity-31-assets.png`](G-6-asset-connectivity-31-assets.png): 전체 31개 자산
- [`G-6-AUTO_WEIGHT_01-no-connectivity.png`](G-6-AUTO_WEIGHT_01-no-connectivity.png): Asset Type 미지정, Shop Floor Systems 0개
- [`G-6-INDICATOR_PY_MOCK-OPCUA.png`](G-6-INDICATOR_PY_MOCK-OPCUA.png): `python_mock_mc` / `OpcUaConnector` / `OPCUA`

## G-7 Plant 후보

- [`G-7-PHMA1-process-plant.png`](G-7-PHMA1-process-plant.png): PHMA1 / 제약프로세스 / Process
- [`G-7-P_T_02-process-plant.png`](G-7-P_T_02-process-plant.png): P_T_02 / 테스트2 (대상웰라이프) / Process
