class Solution:

    def encode(self, strs: List[str]) -> str:
     
      strs = "-".join(strs)            
      print(strs)
      return strs

    def decode(self, s: str) -> List[str]:
        s = list(s.split("-"))
        return s