param(
  [Parameter(Mandatory = $true)][string]$Out,
  [string]$Widths = '1280,1100,1000,900,800,750,720,702,700,660,620,600',
  [int]$FrameHeight = 1008,
  [int]$SettleMs = 1100,
  [switch]$NoMin
)
# Resizes the Claude window through a list of content widths (CSS px at the window's scale),
# captures each, finds the smallest size Windows lets it take, and puts the window back as it was.
# Sends no keys or clicks to the app. Coordinates are physical pixels.
# First run measure.ps1 -Action save -Out <dir>, which writes <dir>/placement.txt; this script reads it
# from the parent of its own -Out (for example -Out <dir>/run1) and restores it at the end. save keeps a
# placement.txt it finds, so delete an old one first, or the window goes back to an old placement.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class MeasureW2 {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [StructLayout(LayoutKind.Sequential)] public struct WINDOWPLACEMENT { public int length; public int flags; public int showCmd; public POINT ptMin; public POINT ptMax; public RECT rcNormal; }
  [DllImport("user32.dll")] static extern IntPtr SetThreadDpiAwarenessContext(IntPtr ctx);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("dwmapi.dll")] static extern int DwmGetWindowAttribute(IntPtr h, int attr, out RECT r, int size);
  [DllImport("user32.dll")] static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [DllImport("user32.dll")] static extern bool GetWindowPlacement(IntPtr h, ref WINDOWPLACEMENT p);
  [DllImport("user32.dll")] static extern bool SetWindowPlacement(IntPtr h, ref WINDOWPLACEMENT p);
  [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
  [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] static extern uint GetDpiForWindow(IntPtr h);
  public static void Aware() { SetThreadDpiAwarenessContext(new IntPtr(-4)); }

  public static string Info(IntPtr h) {
    Aware();
    RECT wr, cr, ef; GetWindowRect(h, out wr); GetClientRect(h, out cr);
    DwmGetWindowAttribute(h, 9, out ef, Marshal.SizeOf(typeof(RECT)));
    return string.Format("dpi={0} window={1},{2},{3},{4} frame={5}x{6} client={7}x{8}",
      GetDpiForWindow(h), wr.L, wr.T, wr.R, wr.B, ef.R - ef.L, ef.B - ef.T, cr.R, cr.B);
  }

  public static int[] Frame(IntPtr h) {
    Aware();
    RECT wr, ef; GetWindowRect(h, out wr);
    DwmGetWindowAttribute(h, 9, out ef, Marshal.SizeOf(typeof(RECT)));
    return new int[] { ef.R - ef.L, ef.B - ef.T, (wr.R - wr.L) - (ef.R - ef.L), (wr.B - wr.T) - (ef.B - ef.T) };
  }

  public static void Unmax(IntPtr h) { Aware(); ShowWindow(h, 9); }

  public static bool Place(IntPtr h, int x, int y, int w, int hgt) {
    Aware();
    return SetWindowPos(h, IntPtr.Zero, x, y, w, hgt, 0x0004 | 0x0010); // NOZORDER | NOACTIVATE
  }

  public static string Restore(IntPtr h, int flags, int showCmd, int l, int t, int r, int b) {
    Aware();
    WINDOWPLACEMENT p = new WINDOWPLACEMENT(); p.length = Marshal.SizeOf(typeof(WINDOWPLACEMENT)); GetWindowPlacement(h, ref p);
    p.flags = flags; p.showCmd = showCmd; p.rcNormal.L = l; p.rcNormal.T = t; p.rcNormal.R = r; p.rcNormal.B = b;
    return SetWindowPlacement(h, ref p) ? "restored" : "restore failed";
  }

  public static string Capture(IntPtr h, string path) {
    Aware();
    RECT wr, ef; GetWindowRect(h, out wr);
    DwmGetWindowAttribute(h, 9, out ef, Marshal.SizeOf(typeof(RECT)));
    int w = wr.R - wr.L, hgt = wr.B - wr.T;
    using (Bitmap bmp = new Bitmap(w, hgt, PixelFormat.Format32bppArgb)) {
      using (Graphics g = Graphics.FromImage(bmp)) {
        IntPtr hdc = g.GetHdc();
        bool ok = PrintWindow(h, hdc, 2); // PW_RENDERFULLCONTENT
        g.ReleaseHdc(hdc);
        if (!ok) return "PrintWindow failed";
      }
      int ox = Math.Max(0, ef.L - wr.L), oy = Math.Max(0, ef.T - wr.T);
      int ew = Math.Min(ef.R - ef.L, w - ox), eh = Math.Min(ef.B - ef.T, hgt - oy);
      using (Bitmap crop = bmp.Clone(new Rectangle(ox, oy, ew, eh), bmp.PixelFormat)) { crop.Save(path, ImageFormat.Png); }
      return string.Format("saved {0}x{1}", ew, eh);
    }
  }
}
'@
$proc = Get-Process -Name claude -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $proc) { throw 'No Claude window found' }
$h = $proc.MainWindowHandle
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$saved = Join-Path (Split-Path $Out -Parent) 'placement.txt'
if (-not (Test-Path $saved)) { throw "no saved placement at $saved; run measure.ps1 -Action save first" }
$v = (Get-Content $saved).Split(' ') | ForEach-Object { [int]$_ }
try {
  [MeasureW2]::Unmax($h); Start-Sleep -Milliseconds 600
  # The invisible resize borders: window size minus visible frame size.
  $null = [MeasureW2]::Place($h, 0, 0, 1400, $FrameHeight); Start-Sleep -Milliseconds 600
  $f = [MeasureW2]::Frame($h); $bx = $f[2]; $by = $f[3]
  "borders: {0} wide, {1} high (window minus visible frame)" -f $bx, $by
  foreach ($css in ($Widths.Split(',') | ForEach-Object { [int]$_ })) {
    $frameW = [int][Math]::Round($css * 1.5) + 4   # content plus a 2 px edge each side
    $null = [MeasureW2]::Place($h, 0, 0, $frameW + $bx, $FrameHeight + $by)
    Start-Sleep -Milliseconds $SettleMs
    $p = Join-Path $Out ("w{0}.png" -f $css)
    "{0,5} css: {1} | {2}" -f $css, [MeasureW2]::Info($h), [MeasureW2]::Capture($h, $p)
  }
  if (-not $NoMin) {
  # The smallest size Windows lets the window take.
  $null = [MeasureW2]::Place($h, 0, 0, 200, $FrameHeight + $by); Start-Sleep -Milliseconds $SettleMs
  "min width : {0} | {1}" -f [MeasureW2]::Info($h), [MeasureW2]::Capture($h, (Join-Path $Out 'minw.png'))
  $null = [MeasureW2]::Place($h, 0, 0, 1400, 150); Start-Sleep -Milliseconds $SettleMs
  "min height: {0} | {1}" -f [MeasureW2]::Info($h), [MeasureW2]::Capture($h, (Join-Path $Out 'minh.png'))
  $null = [MeasureW2]::Place($h, 0, 0, 200, 150); Start-Sleep -Milliseconds $SettleMs
  "min both  : {0} | {1}" -f [MeasureW2]::Info($h), [MeasureW2]::Capture($h, (Join-Path $Out 'minwh.png'))
  }
}
finally {
  "put back  : " + [MeasureW2]::Restore($h, $v[0], $v[1], $v[2], $v[3], $v[4], $v[5])
  Start-Sleep -Milliseconds 600
  "now       : " + [MeasureW2]::Info($h)
}
