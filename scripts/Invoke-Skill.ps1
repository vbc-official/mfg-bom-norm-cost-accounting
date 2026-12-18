<#
.SYNOPSIS
PowerShell runner for standalone skill repository mfg-bom-norm-cost-accounting.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mfg-bom-norm-cost-accounting'
)

$ErrorActionPreference = 'Stop'
$SkillId = '276'
$SkillSlug = 'mfg-bom-norm-cost-accounting'
$RepoUrl = 'https://github.com/vbc-official/mfg-bom-norm-cost-accounting.git'

$RequiredInputs = @(
    @{ Field = 'Bản vẽ kỹ thuật và công thức sản phẩm'; Detail = 'Danh mục chi tiết linh kiện, nguyên liệu chính, phụ liệu, bao bì và bán thành phẩm cấu thành 1 đơn vị thành phẩm.' },
    @{ Field = 'Tỷ lệ hao hụt định mức'; Detail = 'Tỷ lệ phế liệu cắt gọt, bay hơi, thử máy hoặc hao hụt công đoạn được bộ phận Kỹ thuật và Sản xuất phê duyệt.' },
    @{ Field = 'Dữ liệu đơn giá vật tư và nhân công'; Detail = 'Giá nhập kho bình quân gia quyền hoặc FIFO của NVL, đơn giá nhân công trực tiếp theo giờ công hoặc sản phẩm.' },
    @{ Field = 'Chi phí sản xuất chung (Overhead)'; Detail = 'Khấu hao máy móc, điện nước xưởng, lương quản lý phân xưởng, bảo trì và tiêu thức phân bổ (giờ máy, giờ công, sản lượng).' },
    @{ Field = 'Số liệu sản lượng và dở dang (WIP)'; Detail = 'Sản lượng nhập kho thành phẩm trong kỳ và mức độ hoàn thành của bán thành phẩm dở dang cuối kỳ.' }
)
$Checklist = @(
    'Bảng cấu trúc Multi-level BOM chuẩn có mã vật tư, đơn vị tính, định mức Net, tỷ lệ hao hụt và định mức Gross.',
    'Bảng tính Giá thành tiêu chuẩn (Standard Cost Sheet) và Giá thành thực tế theo từng mã sản phẩm/lệnh sản xuất.',
    'Báo cáo phân tích chênh lệch chi phí NVL, nhân công và sản xuất chung (Standard vs Actual Variance).',
    'Quy trình kiểm soát thay đổi kỹ thuật (ECN) và phê duyệt phiên bản BOM trước khi chạy lệnh sản xuất.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Định mức nguyên vật liệu (BOM) và tính giá thành sản xuất'
            Category = 'Sản xuất, Chất lượng, ISO & An toàn'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
