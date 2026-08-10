# SAP Help Portal PDF -> 텍스트 추출기
#
# 이 PDF들은 서브셋 폰트 + 헥사 인코딩이라 일반 도구 없이는 글자가 깨집니다.
# 폰트별 ToUnicode CMap을 파싱해서 페이지 단위로 정확히 복원합니다.
# (poppler / python 없이 .NET만으로 동작)
#
# 사용법:
#   .\Extract-PdfText.ps1 -OutDir .\out -Pdf "..\SAP Digital Manufacturing\POD 2.0\POD 2.0.pdf"
#   .\Extract-PdfText.ps1 -OutDir .\out -Pdf @("a.pdf","b.pdf")
#
# 출력: <OutDir>\<파일명>.txt  — "<<<PAGE n>>>" 마커로 PDF 페이지 번호가 표시됨
# 이후 Grep/ripgrep으로 검색하면 됨. 400페이지 기준 1~20초.

param(
  [Parameter(Mandatory = $true)][string[]]$Pdf,
  [Parameter(Mandatory = $true)][string]$OutDir
)

$srcPath = Join-Path $PSScriptRoot 'PdfText.cs'
if (-not (Test-Path $srcPath)) { throw "PdfText.cs를 찾을 수 없습니다: $srcPath" }

if (-not ([System.Management.Automation.PSTypeName]'PdfText').Type) {
  Add-Type -TypeDefinition (Get-Content $srcPath -Raw) `
           -ReferencedAssemblies System.IO.Compression, System.IO.Compression.FileSystem
}

if (-not (Test-Path $OutDir)) { New-Item -ItemType Directory -Force $OutDir | Out-Null }

foreach ($f in $Pdf) {
  $full = (Resolve-Path $f).Path
  $name = [System.IO.Path]::GetFileNameWithoutExtension($full)
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $t = [PdfText]::Extract($full)
  $out = Join-Path $OutDir ($name + '.txt')
  [System.IO.File]::WriteAllText($out, $t, (New-Object System.Text.UTF8Encoding($false)))
  '{0,-55} {1,8} chars  {2,6}s' -f $name, $t.Length, [math]::Round($sw.Elapsed.TotalSeconds, 1)
}
