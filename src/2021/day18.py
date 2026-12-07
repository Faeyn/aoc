import json
from pathlib import Path
from typing import Optional

with open(Path(__file__).parent / ".input/day18") as f:  # pyright: ignore[reportCallIssue]
    data = f.read().split()

data = [
    "[[[0,[4,5]],[0,0]],[[[4,5],[2,6]],[9,5]]]",
    "[7,[[[3,7],[4,3]],[[6,3],[8,8]]]]",
    "[[2,[[0,8],[3,4]]],[[[6,7],1],[7,[1,6]]]]",
    "[[[[2,4],7],[6,[0,5]]],[[[6,8],[2,8]],[[2,1],[4,5]]]]",
    "[7,[5,[[3,8],[1,4]]]]",
    "[[2,[2,2]],[8,[8,1]]]",
    "[2,9]",
    "[1,[[[9,3],9],[[9,0],[0,7]]]]",
    "[[[5,[7,4]],7],1]",
    "[[[[4,2],2],6],[8,7]]",
]

test = json.loads("[[1,2],[[3,4],5]]")
sfn1 = [1, 2]
sfn2 = [[3, 4], 5]


class Node:
    def __init__(self, l: list):

        if isinstance(l[0], Node | int):
            self.left = l[0]
        else:
            self.left = Node(l[0])

        if isinstance(l[1], Node | int):
            self.right = l[1]
        else:
            self.right = Node(l[1])

        self.is_left_node = isinstance(self.left, Node)
        self.is_right_node = isinstance(self.right, Node)

    def explode(self, layer=0):
        if self.is_left_node:
            self.left.explode(layer + 1)

        if self.is_right_node:


    def __str__(self):
        return f"[{self.left.__str__()}, {self.right.__str__()}]"

    def __add__(self, val):
        new_parent = Node([self, val])
        self.parent = new_parent
        val.parent = new_parent
        return new_parent


sfn1 = Node(sfn1)
sfn2 = Node(sfn2)
sfn3 = sfn1 + sfn2
