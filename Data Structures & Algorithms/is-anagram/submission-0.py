class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False
        s_list="".join(sorted(s))
        t_list="".join(sorted(t))
        for i in range(len(s_list)):
            if s_list[i] != t_list[i]:
                return False
        return True


        