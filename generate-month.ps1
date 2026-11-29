
param(
    [string]$Month
)

$SheetId = "1Whv4ZlMoBG4TabvzfPl7Eo03i2h0is1LsWd7Lg4nQSI"
$Credentials = Join-Path $PSScriptRoot "service-account.json"

$Args = @(
    (Join-Path $PSScriptRoot "generate.py")
    "--mode"
    "monthly"
    "--sheet-id"
    $SheetId
    "--credentials"
    $Credentials
)

if ($Month) {
    $Args += "--month"
    $Args += $Month
}

python @Args
