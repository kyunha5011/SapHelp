# SAP Help 로컬 사본·출처대장 — LB01 ERP

> **기준일**: 2026-07-31
> **범위**: SAP Cloud ERP Public Edition에서 `LB01` 신규 플랜트와 시연 마스터를 설정할 때 사용하는 공식 SAP Help
> **원칙**: 로컬 사본은 검색·검토 편의를 위한 스냅샷이며, 실제 구성 전에는 원문의 최신 버전과 현재 테넌트의 구성 환경을 함께 확인한다.

---

## 1. 로컬 보관 현황

| 공식 Help 묶음 | 로컬 위치 | 공식 다운로드 시작 URL | 생성 시각(KST) | 주제 | 용도 |
|---|---|---|---|---:|---|
| Set Up Your SAP S/4HANA Cloud Public Edition | [`docs/sap-s4hana-cloud-organizational-structure/`](../../../docs/sap-s4hana-cloud-organizational-structure/index.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/e4f3db048a544f70aff470d4bfa131f5.html) | 2026-07-31 14:48:08 | 108 | 조직구조, Plant, Storage Location, 조직 관계, 구성 환경 |
| Production Planning and Control | [`docs/sap-s4hana-cloud-production-planning-and-control/`](../../../docs/sap-s4hana-cloud-production-planning-and-control/index.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/346b7f8aa3604993a229fb421d8333d3.html) | 2026-07-31 13:30:11 | 942 | Work Center, MRP, Master Recipe, Production Version, Process Order |
| Master Data | [`docs/sap-s4hana-cloud-master-data/`](../../../docs/sap-s4hana-cloud-master-data/index.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/95d0bf5468d5b109e10000000a423f68.html) | 2026-07-31 13:36:05 | 638 | Product Master와 플랜트별 자재 필드 |
| Supply Chain | [`docs/sap-s4hana-cloud-batch-inventory-management/`](../../../docs/sap-s4hana-cloud-batch-inventory-management/index.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/546ac23df1254af3baca5d9afe99ed04.html) | 2026-07-31 14:48:08 | 691 | Batch Management, Manage Batches, Goods Movement |
| SAP Digital Manufacturing - Execution | [`docs/sap-digital-manufacturing-execution/`](../../../docs/sap-digital-manufacturing-execution/index.md) | [SAP Help](https://help.sap.com/docs/sap-digital-manufacturing/execution/about-sap-digital-manufacturing-for-execution) | 2026-07-03 22:49:49 | 394 | DM Batch Level과 실행 측 확인 |

`Set Up Your SAP S/4HANA Cloud Public Edition`과 `Supply Chain` 묶음은 `LB01` 신규 플랜트 문서 보강을 위해 2026-07-31에 추가로 내려받았다. 각 `index.md`에는 공식 시작 URL, 생성 시각, SAP Help Deliverable ID, Build 번호와 주제 수가 기록되어 있다.

다운로드 직후 검증 결과:

- 조직구조 묶음: Markdown 109개(주제 108 + index), 이미지 33개, 외부 이미지 참조 0, 누락 이미지 0
- Supply Chain 묶음: Markdown 692개(주제 691 + index), 이미지 184개, 외부 이미지 참조 0, 누락 이미지 0

> 저장소의 `docs/`는 `.gitignore` 대상이다. 따라서 로컬 사본 자체는 커밋 대상이 아니며, 이 출처대장에 공식 URL과 재생성 경로를 남긴다.

---

## 2. `LB01` 작업별 직접 확인 문서

| 작업 | 로컬 문서 | 공식 원문 |
|---|---|---|
| 조직구조 구성 | [Configure Your Organizational Structure](../../../docs/sap-s4hana-cloud-organizational-structure/078-configure-your-organizational-structure.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/1ee4c4d35d7d486785ddcb368eeb7c73.html) |
| Company Code 아래 Plant 추가 | [Adding a Unit to Company Code](../../../docs/sap-s4hana-cloud-organizational-structure/085-adding-a-unit-to-company-code.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/382efe768a544adea282b73f9560e7f3.html) |
| 기존 엔티티를 참조한 신규 Plant 생성 | [Creating a New Plant Based on Current Entity](../../../docs/sap-s4hana-cloud-organizational-structure/087-creating-a-new-plant-based-on-current-entity.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/99faabfe172649a28597998c326bdfb2.html) |
| Plant에 Storage Location 추가 | [Adding a Storage Location to Plant](../../../docs/sap-s4hana-cloud-organizational-structure/088-adding-a-storage-location-to-plant.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/465972441a334c31b48917cbf4c0ea5b.html) |
| Plant에 구매조직 등 관계 추가 | [Adding Relationships of Units to Plant](../../../docs/sap-s4hana-cloud-organizational-structure/089-adding-relationships-of-units-to-plant.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/b1d01a72a29e4a7fa59983a3789669cf.html) |
| 조직 계층 확인 | [Viewing the Organizational Structure Hierarchy](../../../docs/sap-s4hana-cloud-organizational-structure/102-viewing-the-organizational-structure-hierarchy.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/b249d650b15e4b3d9fc2077ee921abd0/8465cb83f6a74ac6a226af198c0d6642.html) |
| Product Master | [Manage Product Master Data](../../../docs/sap-s4hana-cloud-master-data/025-manage-product-master-data.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/0483875792f25c08e10000000a441470.html) |
| Work Center | [Manage Work Centers](../../../docs/sap-s4hana-cloud-production-planning-and-control/014-manage-work-centers.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/6f957d2464b746c4b6485b49051dbab4.html) |
| 생산 BOM 생성·유지 | (로컬 사본 미보유 — `scripts/export_sap_help.py`로 추가 예정) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/82cc8757c483ad6be10000000a4450e5.html) |
| Master Recipe | [Manage Master Recipes](../../../docs/sap-s4hana-cloud-production-planning-and-control/094-manage-master-recipes.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/044193180a83415f93949c9939015206.html) |
| Production Version | [Manage Production Versions - C223](../../../docs/sap-s4hana-cloud-production-planning-and-control/115-manage-production-versions-c223.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/2f691c439df24825b1b2a4f845a466fa.html) |
| MRP 기본 데이터 전제(구성 액티비티 목록) | [Basic Data for pMRP](../../../docs/sap-s4hana-cloud-production-planning-and-control/292-basic-data-for-pmrp.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e8c6bd131b9d471698716f65e5852e97.html) |
| Process Order Type 종속 구성 | [Change Documents for Process Order](../../../docs/sap-s4hana-cloud-production-planning-and-control/494-change-documents-for-process-order.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/a025a072448f417cb3705a53134c56d6.html) |
| Process Order 개념·필수 정보 | [Process Order](../../../docs/sap-s4hana-cloud-production-planning-and-control/485-process-order.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/788d91d41b294b1bb21d914c68aa3d71.html) |
| Public Edition Batch Level | [Batch Management](../../../docs/sap-s4hana-cloud-batch-inventory-management/002-batch-management.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/546ac23df1254af3baca5d9afe99ed04.html) |
| Batch 조회·유지 | [Manage Batches](../../../docs/sap-s4hana-cloud-batch-inventory-management/004-manage-batches.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/34b021588aee0a02e10000000a44147b.html) |
| 재고·자재이동 전기 | [Post Goods Movement](../../../docs/sap-s4hana-cloud-batch-inventory-management/482-post-goods-movement.md) | [SAP Help](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/38b1ba53422bb54ce10000000a174cb4.html) |
| DM Batch Level | [Batch Level](../../../docs/sap-digital-manufacturing-execution/053-batch-level.md) | [SAP Help](https://help.sap.com/docs/sap-digital-manufacturing/execution/batch-level) |

---

## 3. 재생성 방법

내보내기는 저장소의 [`scripts/export_sap_help.py`](../../../scripts/export_sap_help.py)를 사용한다. 공식 Help의 전체 TOC, 본문, 이미지를 Markdown과 로컬 이미지로 저장하고 `index.md`에 출처·생성시각·빌드를 기록한다.

```bash
python3 scripts/export_sap_help.py \
  --url '<위 표의 공식 다운로드 시작 URL>' \
  --out '<위 표의 로컬 위치>' \
  --workers 8
```

macOS Python에서 인증서 오류가 나면 [`scripts/export_sap_s4hana_help.sh`](../../../scripts/export_sap_s4hana_help.sh)의 시스템·로그인 키체인 CA 번들 생성 방식을 적용한다. 인증서를 검증하지 않는 방식으로 우회하지 않는다.
