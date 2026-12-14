param([string]$Png, [int]$X0, [int]$Y0, [int]$X1, [int]$Y1, [int]$Dark = 160)
# Bounding box of pixels darker than $Dark (by their mean channel) inside a rectangle.
Add-Type -AssemblyName System.Drawing
$b = New-Object System.Drawing.Bitmap $Png
$minx = 99999; $miny = 99999; $maxx = -1; $maxy = -1
for ($y = $Y0; $y -le $Y1; $y++) { for ($x = $X0; $x -le $X1; $x++) {
  $c = $b.GetPixel($x, $y); if ((($c.R + $c.G + $c.B) / 3) -lt $Dark) {
    if ($x -lt $minx) { $minx = $x }; if ($x -gt $maxx) { $maxx = $x }
    if ($y -lt $miny) { $miny = $y }; if ($y -gt $maxy) { $maxy = $y } } } }
$b.Dispose()
"dark box: x {0}-{1}, y {2}-{3} (image px); middle y {4}" -f $minx, $maxx, $miny, $maxy, (($miny + $maxy) / 2)
