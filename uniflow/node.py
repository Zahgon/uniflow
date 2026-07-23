
from typing import Any, Mapping, Optional, Sequence


class Node:

    def __init__(
        self,
        name: str,
        value_dict: Mapping[str, Any],
        prev_nodes: Optional[Sequence["Node"]] = None,
        next_nodes: Optional[Sequence["Node"]] = None,
        is_end: Optional[bool] = False,
    ) -> None:
        """Node class constructor for uniflow.

        Args:
            name (str): Name of the node.
            value_dict (Mapping[str, Any]): Value dictionary of the node.
            prev_nodes (Optional[Sequence["Node"]]): Previous nodes of the node.
            next_nodes (Optional[Sequence["Node"]]): Next nodes of the node.
            is_end (Optional[bool]): Whether the node is end node or not.
        """
        self._name = name
        self._value_dict = value_dict
        self._is_end = is_end
        self._prev_nodes = list(prev_nodes) if prev_nodes else []
        self._next_nodes = list(next_nodes) if next_nodes else []
        for node in self._prev_nodes:
            node.add_next_node(self)

    @property
    def name(self):
        pass

    @property
    def value_dict(self):
        pass

    @property
    def is_end(self):
        pass

    @property
    def prev_nodes(self):
        pass

    @property
    def next_nodes(self):
        pass

    def add_next_node(self, node: "Node"):
        pass

    def add_prev_node(self, node: "Node"):
        pass

    def get_all(
        self,
        visited: Optional[Sequence["Node"]] = None,
    ) -> Sequence["Node"]:
        pass

    def flatten(self) -> Sequence[Mapping[str, Any]]:
        pass
