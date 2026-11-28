class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        adj = collections.defaultdict(list)

        for w in wordList:
            for j in range(len(w)):
                key = w[:j] + "*" + w[j + 1:]
                adj[key].append(w)

        q = deque([beginWord])
        visited = set(beginWord)
        sol = 1

        while q:
            for _ in range(len(q)):
                w = q.popleft()


                if w == endWord:
                    return sol

                for j in range(len(w)):
                    pattern = w[:j] + "*" + w[j + 1:]

                    for nei in adj[pattern]:
                        if nei not in visited:
                            q.append(nei)
                            visited.add(nei)
            sol += 1

        return 0

    