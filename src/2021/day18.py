import json
from pathlib import Path
from re import L

with open(Path(__file__).parent / ".input/day18") as f:  # pyright: ignore[reportCallIssue]
    data = f.read().split()

data = """
[[[0,[4,5]],[0,0]],[[[4,5],[2,6]],[9,5]]]
[7,[[[3,7],[4,3]],[[6,3],[8,8]]]]
[[2,[[0,8],[3,4]]],[[[6,7],1],[7,[1,6]]]]
[[[[2,4],7],[6,[0,5]]],[[[6,8],[2,8]],[[2,1],[4,5]]]]
[7,[5,[[3,8],[1,4]]]]
[[2,[2,2]],[8,[8,1]]]
[2,9]
[1,[[[9,3],9],[[9,0],[0,7]]]]
[[[5,[7,4]],7],1]
[[[[4,2],2],6],[8,7]]
""".split()

test = json.loads("[[1,2],[[3,4],5]]")
sfn1 = [1, 2]
sfn2 = [[3, 4], 5]



class Node:
    def __init__(self, l: list, parent: Node, layer: int=0):
        self.parent = parent
        self.layer = layer

        if isinstance(l[0], Node):
            l[0].add_layer()
            l[0].parent = self
            self.left = l[0]
        elif isinstance(l[0], int):
            self.left = l[0]
        else:
            self.left = Node(l[0], self, self.layer + 1)

        if isinstance(l[1], Node):
            l[1].add_layer()
            l[1].parent = self
            self.right = l[1]
        elif isinstance(l[1], int):
            self.right = l[1]
        else:
            self.right = Node(l[1], self, self.layer + 1)

    def add_to_right_node(self, val)

    def find_right_most_val(self, val):
        if self.parent.right is self:
            if isinstance(self.parent.left, int):
                self.parent.left += val
                return
            else:
                self.parent.left.find_right_most_val(val)

        if self.parent.left is self:
            self.parent.find_right_most_val(val)

        if isinstance(self.right, int):
            self.right += val
            return
        else:
            self.right


    def explode(self):
        if self.layer == 4:



            self.parent.left += self.left
            self.parent.right += self.right
            return True

        if self.left.explode():
            return True

        if self.right.explode():
            return True

        return False

    def add_layer(self):
        self.layer += 1

    def __str__(self):
        return f"[{self.left.__str__()}, {self.right.__str__()}]"

    def __add__(self, val):
        return Node([self, val])


class RootNode(Node):



sfn1 = Node(sfn1)
sfn2 = Node(sfn2)
sfn3 = sfn1 + sfn2

print(id(sfn2))
print(id(sfn3.right))
print(sfn3.left.parent)
