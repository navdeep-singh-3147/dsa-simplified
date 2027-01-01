"""Small Python helpers that the tests use. The same text runs in the build, in the page and in copied code.
No triple quotes, backslashes or backticks in here: the page embeds the text."""
BASE='''def inplace(f, x, *a):
    f(x, *a)
    return x

def head(f, x, *a):
    k = f(x, *a)
    return x[:k]

def replay(cls, *calls):
    obj = cls()
    return [getattr(obj, name)(*args) for name, *args in calls]
'''
NODES='''class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next
    def __repr__(self):
        return str(self.val)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right
    def __repr__(self):
        return str(self.val)

def ll(values, back=None):
    # makes a linked list. back: the last node points to this position (a circle)
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and back is not None:
        nodes[-1].next = nodes[back]
    return nodes[0] if nodes else None

def vals(node):
    # linked list -> Python list
    out = []
    while node and len(out) < 1000000:
        out.append(node.val)
        node = node.next
    return out

def tree(values):
    # level by level, None for a missing child -> tree
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    level, i = [root], 1
    for node in level:
        for side in ('left', 'right'):
            if i < len(values) and values[i] is not None:
                setattr(node, side, TreeNode(values[i]))
                level.append(getattr(node, side))
            i += 1
    return root

def levels(root):
    # tree -> values level by level, with None for a missing child
    out, level = [], [root]
    for node in level:
        out.append(node.val if node else None)
        if node:
            level += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out
'''
NODE_USE=r'ListNode|TreeNode|\b(?:ll|vals|tree|levels)\('
