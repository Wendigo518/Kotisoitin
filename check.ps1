$ErrorActionPreference='Stop'
$ipAddr = Get-NetIPAddress -AddressFamily IPv4 -IPAddress $env:KOTI_ADDR | Select-Object -First 1
$conn = Get-NetConnectionProfile -InterfaceIndex $ipAddr.InterfaceIndex | Select-Object -First 1
$p = switch ([int]$conn.NetworkCategory) {0 {'Public'} 1 {'Private'} 2 {'Domain'} default {throw 'profile'}}
if (!$conn) {throw 'profile'}
$mask = @{Public=4;Private=2;Domain=1}[$p]
$fw = New-Object -ComObject HNetCfg.FwPolicy2
$profileState = Get-NetFirewallProfile -PolicyStore ActiveStore -Name $p
if (!$profileState -or [int]$profileState.Enabled -notin @(0,1)) {throw "unknown"}
$state = if ([int]$profileState.Enabled -eq 1) {'yes'} else {'no'}
$results = @{tcp='unknown';udp='unknown'}
if ($state -eq 'yes') {
 if ([int]$profileState.AllowInboundRules -eq 0) {$results.tcp='block';$results.udp='block'}
 else {
 foreach ($r in $fw.Rules) {
    if (!$r.Enabled -or $r.Direction -ne 1 -or !($r.Profiles -band $mask)) {continue}
    if (!$r.ApplicationName -or [Environment]::ExpandEnvironmentVariables($r.ApplicationName) -ine $env:KOTI_EXE) {continue}
    foreach ($k in @('tcp','udp')) {
        $proto = if ($k -eq 'tcp') {6} else {17}
        $port = if ($k -eq 'tcp') {'49154'} else {'1900'}
        if ($r.Protocol -ne 256 -and $r.Protocol -ne $proto) {continue}
        if ($r.Protocol -ne 256 -and $r.LocalPorts -and $r.LocalPorts -ne '*' -and ($r.LocalPorts -split ',') -notcontains $port) {continue}
        if ($r.Action -eq 0) {$results[$k]='block'}
        elseif ($r.Action -eq 1 -and $results[$k] -ne 'block') {$results[$k]='allow'}
    }
 }
 }
}
Write-Output ("KOTI "+$p.ToLower()+" "+$state+" "+$results.tcp+" "+$results.udp)
