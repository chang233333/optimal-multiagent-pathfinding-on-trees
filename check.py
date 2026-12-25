#!/usr/bin/env python3
"""Compare actual JSON→Lean→original-ID optimal movies against an independent forward BFS on the unpruned graph."""
import argparse, collections, itertools, json, os, pathlib, subprocess, tempfile
P=pathlib.Path
def instance(L):
    assert L>=2
    p=[0]+list(range(L))
    p += [0,0,L,L,L//2]
    for v in range(1,L):
        p.extend([v]*5)
    d=[0]*len(p)
    for v in range(1,len(p)):d[v]=d[p[v]]+1
    assert len(p)==6*L+1
    return dict(root=0,parents=p,depths=d,starts=[L+1,L+3],goals=[L+4,L+2])
def graph(inp):
    adj=[{i} for i in range(len(inp['parents']))]
    for i,p in enumerate(inp['parents']):
        adj[i].add(p);adj[p].add(i)
    return adj
def nexts(a,adj):
    for b in itertools.product(*(adj[i] for i in a)):
        if b[0]!=b[1] and not (a[0]==b[1] and a[1]==b[0]):yield b
def bfs(inp):
    adj=graph(inp); s=tuple(inp['starts']); g=tuple(inp['goals']); queue=collections.deque([s]);d={s:0}
    while queue:
        a=queue.popleft()
        if a==g:return d[a]
        for b in nexts(a,adj):
            if b not in d:d[b]=d[a]+1;queue.append(b)
    return None
def physical(inp,rows):
    adj=graph(inp)
    return rows[0]==inp['starts'] and rows[-1]==inp['goals'] and all(tuple(b) in nexts(a,adj) for a,b in zip(rows,rows[1:]))
cases=json.loads((P(__file__).parent / "formal/strict_v41/crossing_family.json").read_text())["cases"]
for case in cases:
    tree=instance(case["L"])
    rows=case["original_rows"]
    assert physical(tree,rows)
    assert bfs(tree)==len(rows)-1==case["raw_optimum"]
    print(len(tree["parents"]), "vertices, optimum", len(rows)-1)
