class Solution:
    def isPalindrome(self, s: str) -> bool:
        net_s = "".join(char for char in s if char.isalnum()).lower()
        reverse_net_s = net_s[::-1]
        print(f"net_s: {net_s}")
        print(f"reverse_net_s: {reverse_net_s}")
        return net_s == reverse_net_s