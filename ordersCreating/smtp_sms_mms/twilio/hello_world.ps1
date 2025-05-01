# Twilio Account SID and Auth Token
$AccountSid = "AC35440b63fc00bc0420c37c02593580aa"
$AuthToken = "818aeab8c7707346448f6d6c02e6b12a"

# Twilio API URL for sending SMS
$URL = "https://api.twilio.com/2010-04-01/Accounts/$AccountSid/Messages.json"

# Headers for Authentication (Corrected)
$Headers = @{
    Authorization = "Basic $([Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes(`"${AccountSid}:${AuthToken}`")))"
}

# Message Body (Update these values as needed)
$Body = @{
    Body = "Hello from Twilio via PowerShell!"
    From = "+your-twilio-number"
    To = "+your-phone-number"
} | ConvertTo-Json -Depth 3

# Sending the POST request
try {
    $Response = Invoke-RestMethod -Uri $URL -Method Post -Headers $Headers -Body $Body -ContentType "application/json"
    Write-Output "Message sent successfully!"
    Write-Output "Response SID: $($Response.sid)"
} catch {
    Write-Error "Error sending message: $_"
}
