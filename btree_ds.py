#!/usr/bin/env python3
"""btree_ds - B-tree data structure implementation."""
import sys, random

class BTreeNode:
    def __init__(self, t, leaf=True):
        self.t=t; self.leaf=leaf; self.keys=[]; self.children=[]

class BTree:
    def __init__(self, t=3): self.root=BTreeNode(t); self.t=t
    def search(self, k, node=None):
        if node is None: node=self.root
        i=0
        while i<len(node.keys) and k>node.keys[i]: i+=1
        if i<len(node.keys) and node.keys[i]==k: return True
        if node.leaf: return False
        return self.search(k, node.children[i])
    def insert(self, k):
        r=self.root
        if len(r.keys)==2*self.t-1:
            s=BTreeNode(self.t, False); s.children.append(self.root)
            self._split(s,0); self.root=s
        self._insert_nonfull(self.root, k)
    def _insert_nonfull(self, x, k):
        i=len(x.keys)-1
        if x.leaf:
            x.keys.append(0); 
            while i>=0 and k<x.keys[i]: x.keys[i+1]=x.keys[i]; i-=1
            x.keys[i+1]=k
        else:
            while i>=0 and k<x.keys[i]: i-=1
            i+=1
            if len(x.children[i].keys)==2*self.t-1:
                self._split(x,i)
                if k>x.keys[i]: i+=1
            self._insert_nonfull(x.children[i], k)
    def _split(self, x, i):
        t=self.t; y=x.children[i]; z=BTreeNode(t, y.leaf)
        x.keys.insert(i, y.keys[t-1])
        x.children.insert(i+1, z)
        z.keys=y.keys[t:]; y.keys=y.keys[:t-1]
        if not y.leaf: z.children=y.children[t:]; y.children=y.children[:t]
    def display(self, node=None, level=0):
        if node is None: node=self.root
        print(f"{'  '*level}[{', '.join(map(str,node.keys))}]")
        for child in node.children: self.display(child, level+1)

def demo():
    bt=BTree(3)
    vals=list(range(1,21))
    random.shuffle(vals)
    for v in vals: bt.insert(v)
    bt.display()
    print(f"\nSearch 10: {bt.search(10)}, Search 25: {bt.search(25)}")

def main():
    args=sys.argv[1:]
    if not args or args[0]=='demo': demo()

if __name__=='__main__': main()
