# I-3. SAP Cloud ERP Public Edition 배치 레벨 판정

> 확인일: 2026-07-31
> 계기: ERP Fiori Launchpad에서 `OMCE` 앱을 찾을 수 없음

## 확인 결과

`OMCE`는 Fiori 앱이 아니라 SAP ERP 및 S/4HANA On-Premise/Private 환경의 클래식 SAP GUI 트랜잭션이다. 프로젝트 ERP인 **SAP Cloud ERP Public Edition**에서는 배치 레벨이 다음과 같이 제품 제약으로 정해져 있다.

- 배치번호는 **Material Level**에서 고유하다.
- Batch Level은 구성으로 변경할 수 없다.
- 따라서 Public Edition에 `OMCE` 앱이나 이를 대체하는 Batch Level 변경 구성 액티비티가 없는 것이 정상이다.

SAP DM의 현재 Batch Level은 **`Material Level` (`AT_MATERIAL_LEVEL`)** 이다. ERP와 DM 값이 이미 일치하므로 E-3 확인 항목을 완료 처리한다.

## 환경별 경로 구분

| ERP 환경 | Batch Level 확인·설정 |
|---|---|
| **SAP Cloud ERP Public Edition** | `Material Level` 고정. `OMCE` 해당 없음 |
| S/4HANA Private Edition / On-Premise / SAP ERP | SAP GUI `OMCE` 또는 SPRO → Logistics - General → Batch Management → Specify Batch Level and Activate Status Management |

## 공식 근거

- [SAP Cloud ERP Public Edition — Batch Management](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/546ac23df1254af3baca5d9afe99ed04.html): Public Edition은 Material Level 고정이며 구성에서 변경할 수 없다고 명시
- [SAP S/4HANA On-Premise — Define Batch Level](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6ce333200159404793eb5784647ca0df/feb7d916c2a1403980801c832ef7733b.html): `OMCE`가 IMG/SAP GUI 트랜잭션임을 명시
- [SAP Digital Manufacturing — Batch Level](https://help.sap.com/docs/sap-digital-manufacturing/execution/batch-level): DM과 통합 ERP의 Batch Level 일치 요구

## 판정

- ERP Batch Level: **Material Level** — Public Edition 제품 고정값
- DM Batch Level: **Material Level** — 실측 완료
- 일치 여부: ✅ 일치
- E-3: ✅ 완료
