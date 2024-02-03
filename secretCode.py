secretCode = {
'a': 'z',
'b': 'y',
'c': 'x',
'd': 'w',
'e': 'v',
'f': 'u',
'g': 't',
'h': 's',
'i': 'r',
'j': 'q',
'k': 'p',
'l': 'o',
'm': 'n',
'n': 'm',
'o': 'l',
'p': 'k',
'q': 'j',
'r': 'i',
's': 'h',
't': 'g',
'u': 'f',
'v': 'e',
'w': 'd',
'x': 'c',
'y': 'b',
'z':  'a'
}

theMessage = 'weshouldsneakupandattackherfrombehindtomorrow'

def codeTheMessage(theMessage, secretCode):
    codedMessage = ''
    for char in theMessage:
        codedMessage += secretCode[char]
    return codedMessage

print(codeTheMessage(theMessage, secretCode))

# see also:---------------------------------------------------------------------
def replace_characters(string1, string2):
    if len(string1) != len(string2):
        raise ValueError("Strings must be of equal length")

    replaced_string = ''
    for char1, char2 in zip(string1, string2):
        replaced_string += char2  # Replace char1 with char2
    return replaced_string

# # Example usage:
# string1 = "hello"
# string2 = "world"
# result = replace_characters(string1, string2)
# print(result)  # Output: "wodld"
