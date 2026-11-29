class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}
        for word in words:
            for ch in word:
                if ch not in adj:
                    adj[ch] = set()
        
        # only adjacent pairs carry ordering information
        for i in range(len(words) - 1):
            first = words[i]
            second = words[i + 1]
            shorter = min(len(first), len(second))

            # a longer word cannot come before its own prefix
            if len(first) > len(second) and first[:shorter] == second[:shorter]:
                return ""

            # the first position where they differ gives one ordering fact
            for j in range(shorter):
                if first[j] != second[j]:
                    adj[first[j]].add(second[j])
                    break
        

        visited= {}
        res = []

        def dfs(char):

            if char in visited:
                return visited[char]
            visited[char] = True

            for neighChar in adj[char]:
                if dfs(neighChar):
                    return True
            
            visited[char] = False
            res.append(char)

        
        for char in adj:
            if dfs(char):
                return ""
        
        res.reverse()
        return "".join(res)
