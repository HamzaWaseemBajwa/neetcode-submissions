class Solution:

    def encode(self, strs: List[str]) -> str:
        def encodeLengthList(lengthList: List[int]):
            return ','.join(map(str, lengthList))
        
        def encodePositionList(positionList):
            tempList = []
            for tup in positionList:
                tempList.append(','.join(map(str, tup)))
            return ';'.join(tempList)
        
        def encodeCharMap(charMap : dict):
            tempList = []
            for entry in charMap.items():
                tempStr = str(entry[0]) + ':' + encodePositionList(entry[1])
                tempList.append(tempStr)
            return '|'.join(tempList)
        
        if len(strs) == 0:
            return '0'
        
        if len(strs) == 1 and len(strs[0]) == 0:
            return '00'

        lengthList = []
        charMap = {}
        stringIndex = 0
        for string in strs:
            strLength = 0
            if len(string) == 0:
                lengthList.append(0)
                stringIndex += 1
                continue
            for char in string:
                if ord(char) in charMap:
                    charMap[ord(char)].append((stringIndex, strLength))
                else:
                    charMap[ord(char)] = [(stringIndex, strLength)]
                strLength += 1
            stringIndex += 1
            lengthList.append(strLength)
        encodedLengthList = encodeLengthList(lengthList)
        encodeedCharMap = encodeCharMap(charMap)
        return encodedLengthList + '@' + encodeedCharMap


    def decode(self, s: str) -> List[str]:

        def decodeLengthList(lengthListStr: str):
            return list(map(int, lengthListStr.split(',')))
        
        def decodePositionList(positionListStr: str):
            return list(map(lambda str: tuple(map(int, str.split(','))), positionListStr.split(';')))
        
        def decodeCharMap(charMapStr: str):
            charMap = {}
            tempList = charMapStr.split('|')
            for value in tempList:
                [charOrd, positionListStr] = value.split(':')
                char = chr(int(charOrd))
                positionList = decodePositionList(positionListStr)
                charMap[char] = positionList
            return charMap
        
        if s == '0':
            return []
        
        if s == '00':
            return ['']

        [encodedLengthList, encodeedCharMap] = s.split('@')
        lengthList = decodeLengthList(encodedLengthList)
        charMap = decodeCharMap(encodeedCharMap)
        returnArray = []
        for stringLength in lengthList:
            returnArray.append('' if stringLength == 0 else ['a'] * stringLength)
        for entry in charMap.items():
            for position in entry[1]:
                returnArray[position[0]][position[1]] = entry[0]
        return list(map(lambda elem: ''.join(elem), returnArray))
