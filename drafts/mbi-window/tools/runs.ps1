param(
  [Parameter(Mandatory = $true)][string]$Png,
  # Each scan is "r,<y>,<from>,<to>" (a row) or "c,<x>,<from>,<to>" (a column), in image pixels.
  [Parameter(Mandatory = $true)][string[]]$Scan,
  [int]$Tol = 10,
  # Runs shorter than this are folded into a count, to keep anti-aliased text short.
  [int]$MinLen = 1
)
# Reads a saved screenshot only: no window is found, captured or touched.
# Prints the runs of near-equal colour along each scan: start-end, length, colour.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$bmp = New-Object System.Drawing.Bitmap $Png
try {
  foreach ($s in $Scan) {
    $p = $s.Split(','); $horiz = $p[0] -eq 'r'; $fixed = [int]$p[1]; $from = [int]$p[2]; $to = [int]$p[3]
    $len = if ($horiz) { $bmp.Width } else { $bmp.Height }
    if ($to -lt 0 -or $to -ge $len) { $to = $len - 1 }
    "== $s (image $($bmp.Width)x$($bmp.Height))"
    $get = { param($i) if ($horiz) { $bmp.GetPixel($i, $fixed) } else { $bmp.GetPixel($fixed, $i) } }
    $first = & $get $from; $start = $from; $small = 0
    for ($i = $from + 1; $i -le $to + 1; $i++) {
      $end = $i -gt $to
      if (-not $end) { $c = & $get $i }
      $d = if ($end) { 999 } else { [Math]::Max([Math]::Abs($c.R - $first.R), [Math]::Max([Math]::Abs($c.G - $first.G), [Math]::Abs($c.B - $first.B))) }
      if ($d -gt $Tol) {
        $n = $i - $start
        if ($n -ge $MinLen) {
          if ($small) { "      ($small short runs)"; $small = 0 }
          "{0,5}-{1,-5} len {2,-4} #{3:X2}{4:X2}{5:X2}" -f $start, ($i - 1), $n, $first.R, $first.G, $first.B
        } else { $small++ }
        $start = $i; if (-not $end) { $first = $c }
      }
    }
    if ($small) { "      ($small short runs)" }
  }
} finally { $bmp.Dispose() }
