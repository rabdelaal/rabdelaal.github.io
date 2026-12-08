# OMEGA research artifacts

Preliminary research artifacts from the GROUNDED / OMEGA programme. Not peer reviewed, not production code.

| Archive | Contents | Integrity manifest |
|---|---|---|
| `omega-v11-artifact.zip` | Certified sampling, compute-aware learning, native/WASM kernels, checkpoints, logs | `omega_v11/SHA256SUMS` |
| `omega-v12-artifact.zip` | Joint envelopes, temporal traces, envelope-aware distillation, audit results | `SHA256SUMS.json` |

Verify after extraction (PowerShell):

```powershell
# V11: manifest lines are "<sha256>  ./<file>"
Get-Content omega_v11/SHA256SUMS | ForEach-Object {
    if ($_ -match '^([0-9a-f]{64})\s+\./(.+)$') {
        (Get-FileHash (Join-Path omega_v11 $Matches[2]) -Algorithm SHA256).Hash.ToLower() -eq $Matches[1]
    }
}

# V12: JSON object of "<file>": "<sha256>"
$j = Get-Content SHA256SUMS.json -Raw | ConvertFrom-Json
$j.PSObject.Properties | ForEach-Object {
    (Get-FileHash $_.Name -Algorithm SHA256).Hash.ToLower() -eq $_.Value
}
```

Checkpoint redistribution and licensing remain subject to author review (see the README inside each archive).
