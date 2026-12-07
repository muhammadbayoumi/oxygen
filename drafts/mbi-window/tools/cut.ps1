param(
  [Parameter(Mandatory)][string]$Png,
  [Parameter(Mandatory)][string]$Out,
  [int]$X = 0, [int]$Y = 0, [int]$W = 0, [int]$H = 0,
  [double]$Scale = 1
)
# Cuts one region out of a render of our own page (not the owner's screenshots) and scales it.
Add-Type -AssemblyName System.Drawing
$img = [System.Drawing.Image]::FromFile($Png)
try {
  if ($W -le 0) { $W = $img.Width - $X }
  if ($H -le 0) { $H = $img.Height - $Y }
  $bmp = New-Object System.Drawing.Bitmap ([int]($W * $Scale)), ([int]($H * $Scale))
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.DrawImage($img, (New-Object System.Drawing.Rectangle 0, 0, $bmp.Width, $bmp.Height), (New-Object System.Drawing.Rectangle $X, $Y, $W, $H), [System.Drawing.GraphicsUnit]::Pixel)
  $bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose()
  "saved $Out ($($img.Width)x$($img.Height) source)"
} finally { $img.Dispose() }
