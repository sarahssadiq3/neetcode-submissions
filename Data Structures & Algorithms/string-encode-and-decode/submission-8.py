class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return ""
        if strs == [""]:
            return " "
        encoded_string = ""
        for i, w in enumerate(strs):
            if(i == 0):
                encoded_string = w
            else:
                encoded_string += f"`{w}"
        
        return encoded_string

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        if s == " ":
            return [""]

        strs = s.split("`")
        return strs
