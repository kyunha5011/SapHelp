# SapHelp

SAP Help Portal에서 생성한 참고 문서 아카이브와, 해당 PDF를 검색 가능한 텍스트로 변환하는 도구 모음.

## 구성

```
SAP BTP Connectivity/          Cloud Connector, Destination Service, Connectivity Service 등
SAP Digital Manufacturing/     Execution, POD, Production Connectivity Model, Integration 등
_tools/                        PDF 텍스트 추출기
SAP-DM-칭량-진행상황.md         SAP DM 칭량(Weigh & Dispense) 구축 진행 상황
```

## PDF 텍스트 추출

SAP Help Portal이 생성한 PDF는 **서브셋 폰트 + 헥사 인코딩**이라 일반적인 복사/검색으로는 글자가 깨진다.
`_tools/`의 추출기는 폰트별 ToUnicode CMap을 파싱해 원문을 정확히 복원한다.
외부 의존성 없이 .NET만 사용하므로 poppler나 Python 설치가 필요 없다.

```powershell
.\_tools\Extract-PdfText.ps1 -OutDir .\_out `
  -Pdf ".\SAP Digital Manufacturing\Execution\05. Manufacturing Execution.pdf"
```

여러 파일을 한 번에 처리할 수도 있다.

```powershell
.\_tools\Extract-PdfText.ps1 -OutDir .\_out -Pdf @(
  ".\SAP Digital Manufacturing\POD 1.0\POD 1.0.pdf",
  ".\SAP Digital Manufacturing\Production Connectivity Model\Production Connectivity Model.pdf"
)
```

출력 파일에는 `<<<PAGE n>>>` 마커로 원본 PDF의 페이지 번호가 표시되므로, 검색 결과를 곧바로 원문 페이지와 대조할 수 있다. 400페이지 문서 기준 1~20초 소요.

## 참고

문서 PDF는 SAP Help Portal의 "custom documentation" 기능으로 생성된 것으로, 각 문서 첫 페이지에 명시된 대로 공식 제품 문서의 불완전한 사본이며 운영 용도로 사용하기 위한 것이 아니다. 최신 내용은 [SAP Help Portal](https://help.sap.com)을 참조할 것.
