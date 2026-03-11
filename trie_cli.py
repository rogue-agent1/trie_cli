#!/usr/bin/env python3
"""Trie with prefix search."""
import sys
class Trie:
    def __init__(self): self.c, self.end = {}, False
    def insert(self, w):
        n = self
        for ch in w: n = n.c.setdefault(ch, Trie())
        n.end = True
    def search(self, prefix):
        n = self
        for ch in prefix:
            if ch not in n.c: return []
            n = n.c[ch]
        results = []
        def dfs(node, p):
            if node.end: results.append(p)
            for ch, child in sorted(node.c.items()): dfs(child, p+ch)
        dfs(n, prefix)
        return results
t = Trie()
words = [l.strip() for l in sys.stdin] if len(sys.argv)<2 else open(sys.argv[1]).read().split()
for w in words: t.insert(w)
prefix = sys.argv[2] if len(sys.argv)>2 else sys.argv[1] if len(sys.argv)==2 else ''
for r in t.search(prefix): print(r)
