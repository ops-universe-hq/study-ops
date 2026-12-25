class TrieNode:
    def __init__(self):
        self.child = {}
        self.value = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, pre_xor):
        curr = self.root
        for i in range(31, -1, -1):
            bit = (pre_xor >> i) & 1
            if bit not in curr.child:
                curr.child[bit] = TrieNode()
            curr = curr.child[bit]
        curr.value = pre_xor

    def query(self, pre_xor):
        curr = self.root
        for i in range(31, -1, -1):
            bit = (pre_xor >> i) & 1
            toggled_bit = 1 - bit
            if toggled_bit in curr.child:
                curr = curr.child[toggled_bit]
            elif bit in curr.child:
                curr = curr.child[bit]
            else:
                break
        return pre_xor ^ curr.value

class Solution:
    def maxSubarrayXOR(self, arr: list[int]) -> int:
        trie = Trie()
        max_xor = 0
        pre_xor = 0
        trie.insert(0)

        for x in arr:
            pre_xor ^= x
            trie.insert(pre_xor)
            max_xor = max(max_xor, trie.query(pre_xor))

        return max_xor
