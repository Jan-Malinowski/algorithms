class Node:
    def __init__(self, d, i, left=None, right=None):
        self.data = d
        self.index = i
        self.left = left
        self.right = right

def preOrder(root, ans, curr):
    if root is None:
        return
    if root.left is None and root.right is None:
        if curr=="":
            curr="0"
        ans.append((curr, root.data))
        return

    preOrder(root.left, ans, curr+'0')
    preOrder(root.right, ans, curr+'1')

def huffman(s, freq):
    n=len(s)

    nodes = []

    for i in range(n):
        nodes.append(Node(freq[i], i))
        next_index = n

    while len(nodes)>1:
        nodes.sort(key=lambda x: (x.data, x.index))

        left = nodes.pop(0)
        right = nodes.pop(0)

        new_freq = left.data + right.data
        new_node = Node(new_freq, next_index, left, right)
        next_index += 1

        nodes.append(new_node)

    
    root = nodes[0]
    
    ans = []
    preOrder(root, ans, "")
    
    return ans



s = "abcdef"
freq = [5, 9, 12, 13, 16, 45]
print(huffman(s, freq))