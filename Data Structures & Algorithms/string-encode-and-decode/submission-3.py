class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ";"
        stringLengths = []
        for s in strs:
            stringLength = str(len(s))
            stringLengths.append(stringLength)
        lengthsPart = ",".join(stringLengths)
        stringsPart = "".join(strs)
        return lengthsPart + ';' + stringsPart 

    def decode(self, s: str) -> List[str]:
        if s[0] == ';':
            return []
        delimIndex = 0
        for i in range(0, len(s)):
            if s[i] == ';':
                delimIndex = i
                break
        lengthsPart = s[:delimIndex]
        stringsPart = s[delimIndex+1:]

        stringLengths = []
        strLength = ""
        for c in lengthsPart:
            if c == ',':
                stringLengths.append(int(strLength))
                strLength = ''
            else:
                strLength += c
        stringLengths.append(int(strLength))

        result = []
        lastIndex = 0
        for length in stringLengths:
            currentString = stringsPart[lastIndex : lastIndex + length]
            result.append(currentString)
            lastIndex += length
        return result