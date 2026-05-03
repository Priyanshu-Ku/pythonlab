import heapq

romania_map = {
    'Arad':{'Sibiu':140},
    'Sibiu':{'Arad':140,'Rimnicu Vilcea':80,'Fagaras':99},
    'Rimnicu Vilcea':{'Sibiu':80,'Pitesti':97},
    'Fagaras':{'Sibiu':99,'Bucharest':211},
    'Pitesti':{'Rimnicu Vilcea':97,'Bucharest':101},
    'Bucharest':{}
}

heuristic = {
    'Arad':366,
    'Sibiu':253,
    'Rimnicu Vilcea':193,
    'Fagaras':178,
    'Pitesti':98,
    'Bucharest':0
}

# A* Search Algorithm
def a_star_search(graph,start,goal,heuristic):
    open_list=[]
    heapq.heappush(open_list,(0,start))
    g_score={city:float('inf') for city in graph}
    g_score[start]=0
    while open_list:
        f_score,current = heapq.heappop(open_list)
        if current==goal:
            return g_score[goal]
        for neighbour,distance in graph[current].items():
            tentative_g = g_score[current]+distance

            if tentative_g < g_score[neighbour]:
                g_score[neighbour] = tentative_g
                f_score = tentative_g + heuristic[neighbour]
                heapq.heappush(open_list,(f_score,neighbour))

    return float('inf')

start = 'Arad'
goal = 'Bucharest'
distance = a_star_search(romania_map,start,goal,heuristic)
print(f"Shortest distance from {start} to {goal} is {distance} km")
