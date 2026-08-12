import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

header_font = Font(bold=True, size=11, color="FFFFFF")
header_fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)

def write_sheet(ws, headers, rows, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for j, h in enumerate(headers, 1):
        cell = ws.cell(row=1, column=j, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    for r, row in enumerate(rows, 2):
        for c, val in enumerate(row, 1):
            cell = ws.cell(row=r, column=c, value=val)
            cell.border = thin_border
            cell.alignment = Alignment(vertical="center", wrap_text=True)

# 1. 수량요약
ws = wb.active
ws.title = "수량요약"
write_sheet(ws,
    ["마스터 종류", "건수"],
    [
        ["플랜트 사전 설정", "12항목"],
        ["Work Center", 3],
        ["자재", 6],
        ["BOM", 4],
        ["마스터 레시피", 4],
        ["생산버전", 4],
        ["배치", 6],
        ["초기 재고", 2],
        ["Process Order", 4],
        ["합계", "33건+12항목"],
    ],
    [25, 15],
)

# 2. 플랜트사전설정
ws = wb.create_sheet("플랜트사전설정")
write_sheet(ws,
    ["#", "항목", "처리", "확인 경로", "상태"],
    [
        ["P-1", "Plant LB01 + Company Code 관계", "신규/할당", "CBC > Organizational Structure", "미완료"],
        ["P-2", "Storage Location (원자재/반제품/제품)", "신규", "CBC > LB01 Storage Location", "미완료"],
        ["P-3", "Purchasing Organization", "할당", "CBC > LB01 Relations", "미완료"],
        ["P-4", "Plant 기본정보 (주소/달력/시간대)", "신규/확인", "CBC 조직구조 + 구성 환경", "미완료"],
        ["P-5", "Process Manufacturing Scope (BJ8)", "확인", "CBC > Define Scope > BJ8", "미완료"],
        ["P-6", "MRP 플랜트 파라미터", "신규/복사", "Define Plant Parameters Overview", "미완료"],
        ["P-7", "MRP Controller", "신규/할당", "Define MRP Controllers + F4796", "미완료"],
        ["P-8", "Production Supervisor", "신규/할당", "F1602 > MRP/Work Scheduling", "미완료"],
        ["P-9", "Process Order Type 종속 파라미터", "할당", "구성 액티비티 102810", "미완료"],
        ["P-10", "Control Key / Standard Value Key / Capacity", "재사용/할당", "Define Control Key 등", "미완료"],
        ["P-11", "평가/원가/입출고", "할당/실행확인", "Product Master Accounting + MIGO", "미완료"],
        ["P-12", "ERP>DM 배포 검증", "부분 확인", "DM Integration Message Dashboard", "부분완료"],
    ],
    [5, 42, 15, 45, 10],
)

# 3. Work Center
ws = wb.create_sheet("Work Center")
write_sheet(ws,
    ["코드", "설명", "Plant", "용도", "필수 종속값", "상태"],
    [
        ["LBWGH01", "Lotte Weighing Room 1", "LB01", "칭량 Phase 배정 (O-1~O-3)", "Cost Center, Control Key, Capacity Category", "미완료"],
        ["LBWGH02", "Lotte Weighing Room 2", "LB01", "대체 칭량실 시연", "LBWGH01과 동일 설정", "미완료"],
        ["LBPRD01", "Lotte Production Room 1", "LB01", "생산 Phase 배정", "Cost Center, Capacity", "미완료"],
    ],
    [12, 30, 8, 35, 45, 10],
)

# 4. 자재마스터
ws = wb.create_sheet("자재마스터")
write_sheet(ws,
    ["코드", "설명", "자재유형", "역할", "조달유형", "기본 배치", "UoM", "Batch Mgmt", "상태"],
    [
        ["LTB-RM-01", "Lotte Raw Material 01", "ROH", "원자재 1 (칭량 대상)", "External (F)", "RM01-L001", "KG", "Yes", "미완료"],
        ["LTB-RM-02", "Lotte Raw Material 02", "ROH", "원자재 2 (칭량 대상)", "External (F)", "RM02-L001", "KG", "Yes", "미완료"],
        ["LTB-SF-A", "Lotte Semifinished A", "HALB", "공정 반제품 A", "In-house (E)", "2508001", "KG", "Yes", "미완료"],
        ["LTB-SF-B", "Lotte Semifinished B", "HALB", "공정 반제품 B", "In-house (E)", "2508001", "KG", "Yes", "미완료"],
        ["LTB-SF-C", "Lotte Semifinished C", "HALB", "공정 반제품 C", "In-house (E)", "2508001", "KG", "Yes", "미완료"],
        ["LTB-FG-D", "Lotte Finished Product D", "FERT", "최종 제품", "In-house (E)", "2508001", "KG", "Yes", "미완료"],
    ],
    [15, 30, 8, 22, 15, 12, 6, 12, 10],
)

# 5. BOM
ws = wb.create_sheet("BOM")
write_sheet(ws,
    ["헤더 자재", "기준수량", "컴포넌트", "컴포넌트 수량", "DM 허용오차", "상태"],
    [
        ["LTB-SF-A", "15.500 KG", "LTB-RM-01", "12.500 KG", "+/-2%", "미완료"],
        ["LTB-SF-A", "15.500 KG", "LTB-RM-02", "3.000 KG", "+/-1%", "미완료"],
        ["LTB-SF-B", "15.500 KG", "LTB-RM-01", "12.500 KG", "+/-2%", "미완료"],
        ["LTB-SF-B", "15.500 KG", "LTB-RM-02", "3.000 KG", "+/-1%", "미완료"],
        ["LTB-SF-C", "15.500 KG", "LTB-RM-01", "12.500 KG", "+/-2%", "미완료"],
        ["LTB-SF-C", "15.500 KG", "LTB-RM-02", "3.000 KG", "+/-1%", "미완료"],
        ["LTB-FG-D", "30.000 KG", "LTB-SF-A", "10.000 KG", "-", "미완료"],
        ["LTB-FG-D", "30.000 KG", "LTB-SF-B", "10.000 KG", "-", "미완료"],
        ["LTB-FG-D", "30.000 KG", "LTB-SF-C", "10.000 KG", "-", "미완료"],
    ],
    [15, 15, 15, 15, 15, 10],
)

# 6. 마스터레시피
ws = wb.create_sheet("마스터레시피")
write_sheet(ws,
    ["레시피", "헤더 자재", "Phase 구성", "WEIGH WC", "나머지 WC", "Weighing Relevant", "Auto GR", "상태"],
    [
        ["R-PROD-A", "LTB-SF-A", "0010 WEIGH > 0020 DISPENSE > 0030 PROCESS", "LBWGH01", "LBPRD01", "WEIGH만 Yes", "No", "미완료"],
        ["R-PROD-B", "LTB-SF-B", "0010 WEIGH > 0020 DISPENSE > 0030 PROCESS", "LBWGH01", "LBPRD01", "WEIGH만 Yes", "No", "미완료"],
        ["R-PROD-C", "LTB-SF-C", "0010 WEIGH > 0020 DISPENSE > 0030 PROCESS", "LBWGH01", "LBPRD01", "WEIGH만 Yes", "No", "미완료"],
        ["R-FG-D", "LTB-FG-D", "0010 CHARGE > 0020 COMPLETE", "-", "LBPRD01", "No", "No", "미완료"],
    ],
    [12, 15, 42, 12, 12, 18, 8, 10],
)

# 7. 생산버전
ws = wb.create_sheet("생산버전")
write_sheet(ws,
    ["자재", "버전", "BOM Alternative", "레시피", "Production Line", "상태"],
    [
        ["LTB-SF-A", "P001", "01", "R-PROD-A", "LBPRD01 (권고)", "미완료"],
        ["LTB-SF-B", "P001", "01", "R-PROD-B", "LBPRD01 (권고)", "미완료"],
        ["LTB-SF-C", "P001", "01", "R-PROD-C", "LBPRD01 (권고)", "미완료"],
        ["LTB-FG-D", "F001", "01", "R-FG-D", "LBPRD01 (권고)", "미완료"],
    ],
    [15, 10, 18, 12, 18, 10],
)

# 8. 배치_초기재고
ws = wb.create_sheet("배치_초기재고")
write_sheet(ws,
    ["자재", "배치번호", "초기 재고", "이동유형", "저장위치", "상태"],
    [
        ["LTB-RM-01", "RM01-L001", "100.000 KG", "561", "원자재 저장위치", "미완료"],
        ["LTB-RM-02", "RM02-L001", "100.000 KG", "561", "원자재 저장위치", "미완료"],
        ["LTB-SF-A", "2508001", "0 (오더/GR 시 생성)", "-", "반제품 저장위치", "미완료"],
        ["LTB-SF-B", "2508001", "0 (오더/GR 시 생성)", "-", "반제품 저장위치", "미완료"],
        ["LTB-SF-C", "2508001", "0 (오더/GR 시 생성)", "-", "반제품 저장위치", "미완료"],
        ["LTB-FG-D", "2508001", "0 (오더/GR 시 생성)", "-", "제품 저장위치", "미완료"],
    ],
    [15, 15, 20, 10, 18, 10],
)

# 9. Process Order
ws = wb.create_sheet("Process Order")
write_sheet(ws,
    ["ID", "설명", "헤더 자재", "생산버전", "계획수량", "헤더 배치", "상태 목표", "칭량 WC", "생산 WC", "상태"],
    [
        ["O-1", "반제품 A 생산", "LTB-SF-A", "P001", "15.500 KG", "2508001", "Released", "LBWGH01", "LBPRD01", "미완료"],
        ["O-2", "반제품 B 생산", "LTB-SF-B", "P001", "15.500 KG", "2508001", "Released", "LBWGH01", "LBPRD01", "미완료"],
        ["O-3", "반제품 C 생산", "LTB-SF-C", "P001", "15.500 KG", "2508001", "Released", "LBWGH01", "LBPRD01", "미완료"],
        ["O-4", "제품 D 생산", "LTB-FG-D", "F001", "30.000 KG", "2508001", "Released", "-", "LBPRD01", "미완료"],
    ],
    [6, 18, 15, 10, 13, 12, 10, 12, 12, 10],
)

# 10. DM배포검증
ws = wb.create_sheet("DM배포검증")
write_sheet(ws,
    ["순서", "배포 대상", "DM 확인 화면", "합격 기준", "상태"],
    [
        [1, "자재 6종", "Manage Materials", "LB01, 6종, Releasable, Batch Managed", "미완료"],
        [2, "BOM 4건", "Manage BOMs", "헤더/컴포넌트/기준수량 일치", "미완료"],
        [3, "레시피 4건", "Manage Recipes", "Phase/Work Center/BOM 연결", "미완료"],
        [4, "칭량 Phase", "Phase Details", "WEIGH Phase Weighing Relevant = Yes", "미완료"],
        [5, "허용오차", "Material Consumption", "RM1 +/-2%, RM2 +/-1%", "미완료"],
        [6, "원자재 재고", "Manage Floor Stocks", "원자재 2종 사용가능 수량", "미완료"],
        [7, "Process Order 4건", "Manage Orders", "헤더 자재/상태/Batch = 2508001", "미완료"],
        [8, "Reservation", "Order 상세 Planned BOM", "자재/수량/저장위치 식별", "미완료"],
    ],
    [8, 20, 25, 50, 10],
)

out_path = "d:/SAP/samsung/samsung-bio-poc/projects/lotte-bio/deliverables/10A-ERP-마스터데이터-요약.xlsx"
wb.save(out_path)
print(f"Saved: {out_path}")
print(f"Sheets: {wb.sheetnames}")
