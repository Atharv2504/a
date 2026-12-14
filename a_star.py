import heapq
def a_star(graph,start,goal,h):
    queue=[(h[start],start,[start])]
    visited=set()

    while queue:
        f,node,path=heapq.heappop(queue)
        if node==goal:
            return path,f-h[goal]

        if node in visited:
            continue
        visited.add(node)

        for neighbor,cost in graph[node].items():
            if neighbor not in visited:
                g=(f-h[node])+cost
                heapq.heappush(queue,(g+h[neighbor],neighbor,path+[neighbor]))

    return None,None

graph={
    'A':{'B':1,'C':2},
    'B':{'D':4,'E':2},
    'C':{'F':3,'G':2},
    'D':{},'E':{'G':1},
    'F':{},'G':{}
}
h={
    'A':0,'B':2,'C':3,'D':4,'E':2,'F':5,'G':0
}
path,cost=a_star(graph,'A','G',h)
if path:
    print('->'.join(path))
    print(cost)
else:
    print("solution not found")
