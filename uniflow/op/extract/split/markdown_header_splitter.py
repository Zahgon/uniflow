
import copy
from dataclasses import dataclass
from typing import Dict, List, Sequence

from uniflow.node import Node
from uniflow.op.op import Op


@dataclass
class HeaderType:

    level: int
    name: str
    data: str


@dataclass
class LineType:

    metadata: Dict[str, str]
    content: str


class MarkdownHeaderSplitter(Op):

    headers_to_split_on_default = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
        ("####", "Header 4"),
        ("#####", "Header 5"),
        ("######", "Header 6"),
    ]

    def __call__(
        self,
        nodes: Sequence[Node],
        headers_to_split_on_list: List[tuple] = None,
    ) -> Sequence[Node]:
        """Run Model Op.

        Args:
            nodes (Sequence[Node]): Nodes to run.
            headers_to_split_on_list(List[tuple]): Header list for split.

        Returns:
            Sequence[Node]: Nodes after running.
        """
        output_nodes = []
        for node in nodes:
            value_dict = copy.deepcopy(node.value_dict)
            text = value_dict["text"]
            text = self.header_splitter(text.strip(), headers_to_split_on_list)
            output_nodes.append(
                Node(
                    name=self.unique_name(),
                    value_dict={"text": text},
                    prev_nodes=[node],
                )
            )
        return output_nodes

    def header_splitter(
        self,
        markdown_str: str,
        headers_to_split_on_list: List[tuple] = None,
    ):
        pass
