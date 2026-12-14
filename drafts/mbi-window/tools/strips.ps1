param(
  [Parameter(Mandatory)][string]$Src,      # the folder holding the screenshots as <n>.png
  [Parameter(Mandatory)][string]$Out,
  [Parameter(Mandatory)][string[]]$Cuts,   # "label,n,x,y,w,h" each
  [double]$Scale = 1
)
# Stacks regions of the owner's screenshots under each other, each with its label, into one PNG.
# Local study only: the screenshots carry private text and never leave the machine they are on.
Add-Type -AssemblyName System.Drawing
$src = $Src
$items = foreach ($c in $Cuts) { $p = $c.Split(','); [pscustomobject]@{ L = $p[0]; N = [int]$p[1]; X = [int]$p[2]; Y = [int]$p[3]; W = [int]$p[4]; H = [int]$p[5] } }
$labelH = 18
$width = [int](($items | Measure-Object -Property W -Maximum).Maximum * $Scale)
$height = 0; foreach ($i in $items) { $height += [int]($i.H * $Scale) + $labelH + 6 }
$sheet = New-Object System.Drawing.Bitmap $width, $height
$g = [System.Drawing.Graphics]::FromImage($sheet); $g.Clear([System.Drawing.Color]::FromArgb(255, 200, 200, 200))
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$font = New-Object System.Drawing.Font 'Segoe UI', 9
$cache = @{}; $y = 0
foreach ($i in $items) {
  if (-not $cache.ContainsKey($i.N)) { $cache[$i.N] = [System.Drawing.Image]::FromFile((Join-Path $src "$($i.N).png")) }
  $g.DrawString($i.L, $font, [System.Drawing.Brushes]::Black, 2, $y + 1); $y += $labelH
  $dest = New-Object System.Drawing.Rectangle 0, $y, ([int]($i.W * $Scale)), ([int]($i.H * $Scale))
  $g.DrawImage($cache[$i.N], $dest, (New-Object System.Drawing.Rectangle $i.X, $i.Y, $i.W, $i.H), [System.Drawing.GraphicsUnit]::Pixel)
  $y += [int]($i.H * $Scale) + 6
}
$sheet.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $sheet.Dispose(); $cache.Values | ForEach-Object { $_.Dispose() }
"saved $Out ($width x $height)"
