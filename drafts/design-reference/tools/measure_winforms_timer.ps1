param([int[]]$Intervals = @(1, 10, 14, 16, 30), [int]$Ticks = 64)

# Measures System.Windows.Forms.Timer tick spacing on this machine (PowerShell 5.1 = .NET Framework WinForms,
# the same Timer class the add-in uses). Read-only: creates no files, changes no settings.

Add-Type -AssemblyName System.Windows.Forms
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class TimerRes {
    [DllImport("ntdll.dll")]
    public static extern int NtQueryTimerResolution(out uint min, out uint max, out uint cur);
    [DllImport("user32.dll", SetLastError = true)]
    public static extern bool SystemParametersInfo(uint action, uint param, ref bool value, uint winIni);
}
"@

$min = 0; $max = 0; $cur = 0
[void][TimerRes]::NtQueryTimerResolution([ref]$min, [ref]$max, [ref]$cur)
"timer resolution (ms): coarsest {0:N4}  finest {1:N4}  current {2:N4}" -f ($min / 10000.0), ($max / 10000.0), ($cur / 10000.0)

$anim = $true
[void][TimerRes]::SystemParametersInfo(0x1042, 0, [ref]$anim, 0)
"SPI_GETCLIENTAREAANIMATION = $anim"

foreach ($interval in $Intervals) {
    $script:stamps = New-Object System.Collections.Generic.List[double]
    $script:sw = [System.Diagnostics.Stopwatch]::StartNew()
    $script:timer = New-Object System.Windows.Forms.Timer
    $script:timer.Interval = $interval
    $script:want = $Ticks
    $script:timer.Add_Tick({
        $script:stamps.Add($script:sw.Elapsed.TotalMilliseconds)
        if ($script:stamps.Count -ge $script:want) {
            $script:timer.Stop()
            [System.Windows.Forms.Application]::ExitThread()
        }
    })
    $script:sw.Restart()
    $script:timer.Start()
    [System.Windows.Forms.Application]::Run()
    $script:timer.Dispose()

    $d = New-Object System.Collections.Generic.List[double]
    for ($i = 1; $i -lt $script:stamps.Count; $i++) { $d.Add($script:stamps[$i] - $script:stamps[$i - 1]) }
    $sorted = $d | Sort-Object
    $mean = ($d | Measure-Object -Average).Average
    $p50 = $sorted[[int][Math]::Floor($sorted.Count * 0.5)]
    $p95 = $sorted[[int][Math]::Floor($sorted.Count * 0.95)]
    "Interval {0,3} ms -> first tick {1,6:N1}  mean {2,6:N2}  p50 {3,6:N2}  p95 {4,6:N2}  min {5,6:N2}  max {6,6:N2}  (n={7})" -f `
        $interval, $script:stamps[0], $mean, $p50, $p95, $sorted[0], $sorted[-1], $d.Count
}
