coinSides = {
'1INCH':'long',
'1INCH':'short',
'ARKM':'long',
'CELO':'long',
'CELR':'long',
'DENT':'long',
'GALA':'long',
'GAL':'long',
'GMX':'long',
'HOT':'long',
'ICX':'long',
'MASK':'long',
'MINA':'long',
'MTL':'long',
'ORDI':'long',
'RAD':'long',
'SAND':'long',
'STG':'long',
'SXP':'long',
'THETA':'long',
'VET':'long',
'YFI':'long',

'APT':'short',
'ARPA':'short',
'FIL':'short',
'FTM':'short',
'GRT':'short',
'HIGH':'short',
'ICX':'short',
'MANA':'short',
'MAV':'short',
'YFI':'short',
'ZEC':'short'
}

sideIncoming = 'long'
sideDesired  = coinSides.get('ICX')

print(sideIncoming == sideDesired)

tags: tuple which coin side 