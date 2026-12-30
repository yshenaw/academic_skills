param(
    [Parameter(Mandatory=$true)][string]$Path,
    [ValidateSet('ml','opt','stat','yuxin')][string]$Profile = 'yuxin'
)

$profiles = @{
    ml    = @{ name='ML (Yifei+Xu+He)';        maxWL=5.40; targetWL='<5.35'; sent='17-20'; cv='>=0.45'; we='17-25'; minWe=12; pass='<14%'; form='<7%';  showCausal=$false }
    opt   = @{ name='OPT (Yinyu Ye)';          maxWL=5.20; targetWL='<5.15'; sent='19-25'; cv='>=0.45'; we='15-25'; minWe=12; pass='<25%'; form='<13%'; showCausal=$true  }
    stat  = @{ name='STAT (Emmanuel Candes)';  maxWL=5.20; targetWL='<5.15'; sent='20-27'; cv='>=0.45'; we='17-27'; minWe=12; pass='<22%'; form='<8%';  showCausal=$true  }
    yuxin = @{ name='THEORY (Yuxin Chen)';     maxWL=5.25; targetWL='<5.20'; sent='20-26'; cv='>=0.45'; we='15-25'; minWe=12; pass='<21%'; form='<8%';  showCausal=$true  }
}
$cfg = $profiles[$Profile]

$raw = Get-Content $Path -Raw -Encoding UTF8

# Strip table, figure, and display-math environments line-by-line (O(N), no false positives)
$stripEnvs = @('table','table*','tabular','figure','figure*','equation','equation*','align','align*','gather','gather*','algorithm','algorithmic','tikzpicture')
$sb = New-Object System.Text.StringBuilder
$skipDepth = 0; $skipEnv = ""
foreach ($line in ($raw -split "`r?`n")) {
    $l = $line -replace '(?<!\\)%.*$', ''
    if ($skipDepth -gt 0) {
        if ($l -match "\\end\{$([regex]::Escape($skipEnv))\}") { $skipDepth = 0; $skipEnv = "" }
        continue
    }
    $matched = $false
    foreach ($env in $stripEnvs) {
        if ($l -match "\\begin\{$([regex]::Escape($env))\}") {
            if ($l -notmatch "\\end\{$([regex]::Escape($env))\}") { $skipDepth = 1; $skipEnv = $env }
            $matched = $true; break
        }
    }
    if ($matched) { continue }
    if ($l -match '^\s*\\(section|subsection|subsubsection|paragraph|label)\*?\{') { continue }
    [void]$sb.AppendLine($l)
}

$clean = $sb.ToString()
$clean = [regex]::Replace($clean, '\\cite[a-z]*\*?(?:\[[^\]]*\])?\{[^}]*\}', '[CITE]')
$clean = [regex]::Replace($clean, '\\(ref|eqref|autoref|cref)\{[^}]*\}', '[REF]')
$clean = [regex]::Replace($clean, '\$[^\$]{1,300}\$', '[MATH]')
$clean = [regex]::Replace($clean, '\\(textbf|textit|emph|texttt|textrm)\{([^}]*)\}', '$2')
$clean = [regex]::Replace($clean, '\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?', ' ')

$words = [regex]::Matches($clean, '\b[A-Za-z]+\b') | ForEach-Object { $_.Value }
$avgWL = if ($words.Count -gt 0) { ($words | ForEach-Object { $_.Length } | Measure-Object -Average).Average } else { 0 }

$sents = [regex]::Split(($clean -replace '\s+', ' ').Trim(), '(?<=[.!?])\s+(?=[A-Z0-9\[])') | Where-Object { ([regex]::Matches($_, '\b[A-Za-z0-9]+\b')).Count -ge 3 }
$sentLens = $sents | ForEach-Object { ([regex]::Matches($_, '\b[A-Za-z0-9]+\b')).Count }
$sMean = ($sentLens | Measure-Object -Average).Average
$sStd = [math]::Sqrt((($sentLens | ForEach-Object { [math]::Pow($_ - $sMean, 2) }) | Measure-Object -Average).Average)
$cv = if ($sMean -gt 0) { $sStd / $sMean } else { 0 }

$bannedRe = '\b(crucially|notably|importantly|fundamentally|critically|strikingly|decisively|substantially|consistently|seamlessly|seamless|delve|realm|tapestry|multifaceted|pivotal|leveraging|leverage|unlocks|circumvent|streamlined|designate|operational scaffolding|non-linear disparities|remains an open challenge)\b'
$partRe   = ',\s+(forcing|making|leading|aiming|enabling|allowing|resulting|creating|providing|ensuring|causing|yielding|achieving|outperforming|capturing|requiring|reducing|improving|highlighting|demonstrating|revealing|thereby)\b'
$dashRe   = '—|---|(?<!\d)--(?!\d)'

$issues = @()
$i = 0
foreach ($s in $sents) {
    $i++
    $flags = @()
    if ($s -match $dashRe)   { $flags += 'EM_DASH' }
    if ($s -match $partRe)   { $flags += "PART_TAIL($($Matches[1]))" }
    if ($s -match $bannedRe) { $flags += "BANNED($($Matches[1]))" }
    if ($s -match '\b(rather than|not merely)\b') { $flags += "ANTITHESIS($($Matches[1]))" }
    if ($flags.Count -gt 0) {
        $snip = if ($s.Length -gt 120) { $s.Substring(0,120) + '...' } else { $s }
        $issues += "  [S$i] $($flags -join ', ') -> $snip"
    }
}

$we1k = 1000.0 * ([regex]::Matches($clean, '\b(we|our|us)\b', 'IgnoreCase')).Count / [math]::Max(1, $words.Count)
$passivePct = 100.0 * (($sents | Where-Object { $_ -match '\b(is|are|was|were|be|been|being)\s+[a-z]+(ed|en)\b' }).Count) / [math]::Max(1, $sents.Count)
$formalPct  = 100.0 * (($sents | Where-Object { $_ -match '^\s*(However|Moreover|Furthermore|Therefore|Thus|Hence|Nevertheless|Specifically|In particular|In addition|Consequently),' }).Count) / [math]::Max(1, $sents.Count)
$causalPct  = 100.0 * (($sents | Where-Object { $_ -match '\b(because|since|so that|implies|implying|therefore|thus|hence)\b' }).Count) / [math]::Max(1, $sents.Count)

$pass = ($issues.Count -eq 0 -and $avgWL -lt $cfg.maxWL)
$status = if ($pass) { 'PASS (GREEN)' } else { 'NEEDS SURGICAL FIX' }
Write-Host ("=== STYLE LINT [{0}]: {1} ===" -f $cfg.name, $status)
Write-Host ("Words={0} | AvgWordLen={1:N2} (target {2}) | SentMean={3:N1} (target {4}) | CV={5:N3} (target {6})" -f $words.Count, $avgWL, $cfg.targetWL, $sMean, $cfg.sent, $cv, $cfg.cv)
if ($cfg.showCausal) {
    Write-Host ("We/1k={0:N1} (target {1}) | Passive={2:N1}% (target {3}) | FormalTrans={4:N1}% (target {5}) | Causal={6:N1}%" -f $we1k, $cfg.we, $passivePct, $cfg.pass, $formalPct, $cfg.form, $causalPct)
} else {
    Write-Host ("We/1k={0:N1} (target {1}) | Passive={2:N1}% (target {3}) | FormalTrans={4:N1}% (target {5})" -f $we1k, $cfg.we, $passivePct, $cfg.pass, $formalPct, $cfg.form)
}
if ($we1k -lt $cfg.minWe) {
    Write-Host ("  [WARN] Low active We/our agency ({0:N1}/1k < {1}/1k): replace a few inanimate subjects ('This paper...', 'The barrier...') with active 'We construct / We prove / our analysis...'." -f $we1k, $cfg.minWe)
}
if ($issues.Count -gt 0) {
    Write-Host "Offending sentences ($($issues.Count)):"
    $issues | ForEach-Object { Write-Host $_ }
}
