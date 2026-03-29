#!/usr/bin/env python3
"""Rendezvous hashing — highest random weight."""
import hashlib, sys

def weight(node, key):
    return int(hashlib.sha256(f"{node}:{key}".encode()).hexdigest(), 16)

def get_node(nodes, key):
    return max(nodes, key=lambda n: weight(n, key))

def get_nodes(nodes, key, k=1):
    return sorted(nodes, key=lambda n: weight(n, key), reverse=True)[:k]

if __name__ == "__main__":
    nodes = sys.argv[1:] or ["node-1", "node-2", "node-3", "node-4"]
    from collections import Counter
    dist = Counter()
    for i in range(10000):
        dist[get_node(nodes, f"key-{i}")] += 1
    print(f"Rendezvous hash with {len(nodes)} nodes:")
    for node, count in sorted(dist.items()):
        print(f"  {node}: {count} ({count/100:.1f}%)")
    print(f"\nReplica placement for 'test-key': {get_nodes(nodes, 'test-key', 2)}")
