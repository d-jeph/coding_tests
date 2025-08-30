"""
Design an algorithm to encode a list of strings to a single string.
The encoded string is then decoded back to the original list of strings.

Please implement encode and decode

Example 1:

Input: ["neet","code","love","you"]

Output:["neet","code","love","you"]


"""


class Solution:
    """
    encode: create a string that contains len(s)#s for each string s in strs
    e.g. for input ["neet","code","loved","you"] return "4#need4#code5#loved3#you"
    decode: follow the ecode pattern: loop through the first char until you find #
    extract that part of string, convert to int len, then read then next len chars excluding #
    """

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j

        return res
