import gzip
from collections import deque


graph = {}
Tk = 7
row_order = []

def process_the_graph(u,v):
    if v not in graph:
        graph[v] = []
    if u not in graph:
        graph[u] = [v]
    else:
        graph[u].append(v)


# 读取数据 存入全局graph字典 算是邻接表
def read_data(file_name):
    with open("data/" + file_name ,"rt", encoding="utf-8") as f:
        for line in f:
            x = line.split()
            u = int(x[0]); v = int(x[1])
            process_the_graph(u,v)

read_data("cora.cites")

# 对每个邻接表排序
for nbrs in graph.values():
    nbrs.sort()

for u, nbrs in graph.items():
    # 已经 sort 过了，这里顺便去重（保持有序）
    dedup = []
    last = None
    for v in nbrs:
        if v != last:
            dedup.append(v)
            last = v
    graph[u] = dedup


def greedy_pick_up():
    wait_set = [u for u in graph if len(graph) > 0]

    tiles = []
    tile_q = deque()
    chosen = -1

    while len(wait_set) > 0:

        print(len(wait_set))

        if len(tile_q) == 0 or len(tile_q) == Tk:
            chosen = wait_set[0]
            wait_q = deque(graph[chosen])
        else:
            remain = Tk - len(tile_q)
            best_repeat = 0
            best_chosen = -1
            for u in wait_set:
                prefix = graph[u][:remain]
                ov = sum(1 for x in prefix if x in tile_q)
                if ov > best_repeat:
                    best_repeat = ov
                    best_chosen = u
            if best_chosen == -1:
                chosen = wait_set[0]
                wait_q = deque(graph[chosen])
            else:
                chosen = best_chosen
                wait_q = deque(graph[chosen])



        while len(wait_q) != 0:
            remain = min(Tk - len(tile_q), len(wait_q))
            prefix = list(wait_q)[:remain]
            tile_q.extend(prefix)
            wait_q = deque(list(wait_q)[remain:])
            if len(tile_q) == Tk:
                tiles.append(list(tile_q))
                tile_q = deque()
        else:
            wait_set.remove(chosen)

    if len(tile_q) != 0:
        tiles.append(list(tile_q))

    return tiles


tiles = greedy_pick_up()

repeat_elem = 0
for tile in tiles:
    repeat_elem += len(tile) - len(set(tile))

print("total repeated elements =", repeat_elem)