import sys

f = open('./example.txt', 'r') if '-e' in sys.argv else open('./input.txt', 'r')
n = 10 if '-e' in sys.argv else 1000

lines = f.readlines()
boxes = [[int(m) for m in l.strip().split(',')] for l in lines]


def dist(b1, b2):
    return (b1[0]-b2[0])**2 + (b1[1]-b2[1])**2 + (b1[2]-b2[2])**2


distances = []

for i in range(len(boxes)):
    for j in range(i+1, len(boxes)):
        distances.append([boxes[i], boxes[j], dist(boxes[i], boxes[j])])

distances.sort(key=lambda x: x[2])

graphs = [-1 for _ in range(len(boxes))]
graph_id = 0
graphs_count = []
i = 0
while i < n:
    b1, b2, d = distances[i]
    idx1 = boxes.index(b1)
    idx2 = boxes.index(b2)
    graph1 = graphs[idx1]
    graph2 = graphs[idx2]
    if graph1 == -1 and graph2 == -1:
        graphs[idx1] = graph_id
        graphs[idx2] = graph_id
        graphs_count.append(2)
        graph_id += 1
    elif graph1 != -1 and graph2 == -1:
        graphs[idx2] = graph1
        graphs_count[graph1] += 1
    elif graph1 == -1 and graph2 != -1:
        graphs[idx1] = graph2
        graphs_count[graph2] += 1
    elif graph1 == graph2:
        pass
    else:
        g1_count = graphs_count[graph1]
        g2_count = graphs_count[graph2]
        for j in range(len(graphs)):
            if graphs[j] == graph2:
                graphs[j] = graph1
        graphs_count[graph1] += g2_count
        graphs_count[graph2] = 0
    i += 1


copy_graphs_count = graphs_count.copy()
graphs_count.sort(reverse=True)
print("Product of the sizes of the three largest graphs:", graphs_count[0] *
      graphs_count[1] * graphs_count[2])

graphs_count = copy_graphs_count
b1, b2, d = distances[i]
while max(graphs_count) < len(boxes):
    b1, b2, d = distances[i]
    idx1 = boxes.index(b1)
    idx2 = boxes.index(b2)
    graph1 = graphs[idx1]
    graph2 = graphs[idx2]
    if graph1 == -1 and graph2 == -1:
        graphs[idx1] = graph_id
        graphs[idx2] = graph_id
        graphs_count.append(2)
        graph_id += 1
    elif graph1 != -1 and graph2 == -1:
        graphs[idx2] = graph1
        graphs_count[graph1] += 1
    elif graph1 == -1 and graph2 != -1:
        graphs[idx1] = graph2
        graphs_count[graph2] += 1
    elif graph1 == graph2:
        pass
    else:
        g1_count = graphs_count[graph1]
        g2_count = graphs_count[graph2]
        for j in range(len(graphs)):
            if graphs[j] == graph2:
                graphs[j] = graph1
        graphs_count[graph1] += g2_count
        graphs_count[graph2] = 0
    i += 1

print("product of the last two boxes:", b1[0] * b2[0])
