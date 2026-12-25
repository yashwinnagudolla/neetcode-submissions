class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_map = {}
        for char in s1:
            s1_map[char] = s1_map.get(char,0) + 1

        window_size = len(s1)
        s2_map = {}

        for i in range(window_size):
            char = s2[i]
            s2_map[char] = s2_map.get(char,0) + 1

        if s1_map == s2_map:
            return True

        for i in range(window_size, len(s2)):
            new_char = s2[i]
            s2_map[new_char] = s2_map.get(new_char, 0) + 1

            char_old = s2[i - window_size]
            s2_map[char_old] -= 1

            if s2_map[char_old] == 0:
                del s2_map[char_old]

            if s1_map == s2_map:
                return True
        return False

