# F-8 DKS 커스텀 앱 화면 기록

- 실사 시각: 2026-07-28
- 조회 전용으로 확인함

## Launchpad 검색 결과

`DKS` 검색 시 다음 5개 앱이 표시됨.

1. `DKS - Resource Dispatching`
2. `DKS - Shop Stock 상세`
3. `DKS - Shop Order 관리`
4. `DKS - 공정/레시피 관리`
5. `DKS - Shop Stock 관리`

## DKS - Shop Stock 관리

- 플랜트 `1710`: `POD with ID PodConfigBO:1710,FLOOR-STOCK does not exist at the current plant.`
- 플랜트 `2000`: `POD with ID PodConfigBO:2000,FLOOR-STOCK does not exist at the current plant.`
- 플랜트 `P_SECT`: `FLOOR-STOCK` POD가 로드되어 `Shop Stock 관리`, `Current Time`, `Show Messages`, `Stock Detail`이 표시됨.
- `P_SECT` 오류 원문: `Plugin dksdmkjj.ext.viewplugins.exampleViewPlugin is not available. Possible causes are: the service is disabled, a network issue is preventing access to the URL, or a server is down.`

판정: DKS 커스텀 앱과 `P_SECT`용 POD 배포 이력은 확인되나, 현재 확장 플러그인이 사용 불가하여 실제 재고 목록·필터·컬럼은 확인할 수 없음.
