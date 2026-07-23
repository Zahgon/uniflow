
import copy
from typing import List, Sequence

from uniflow.node import Node
from uniflow.op.extract.load.utils import read_file
from uniflow.op.op import Op

TEXT_TAGS: List[str] = ["p", "a", "td", "span", "font"]
LIST_ITEM_TAGS: List[str] = ["li", "dd"]
LIST_TAGS: List[str] = ["ul", "ol", "dl"]
HEADING_TAGS: List[str] = ["h1", "h2", "h3", "h4", "h5", "h6"]
TABLE_TAGS: List[str] = ["table", "tbody", "td", "tr"]
TEXTBREAK_TAGS: List[str] = ["br"]
PAGEBREAK_TAGS: List[str] = ["hr"]
EMPTY_TAGS: List[str] = PAGEBREAK_TAGS + TEXTBREAK_TAGS
HEADER_OR_FOOTER_TAGS: List[str] = ["header", "footer"]
SECTION_TAGS: List[str] = ["div", "pre"]


class ExtractHTMLOp(Op):

    def __init__(self, name: str) -> None:
        try:
            import requests  # pylint: disable=import-outside-toplevel
            from bs4 import BeautifulSoup  # pylint: disable=import-outside-toplevel
        except ModuleNotFoundError as exc:
            raise ModuleNotFoundError(
                "Please install bs4. You can use `pip install bs4` to install them."
            ) from exc

        super().__init__(name)
        self._requests_client = requests
        self._beautiful_soup_parser = BeautifulSoup

    def __call__(self, nodes: Sequence[Node]) -> Sequence[Node]:
        """Run Model Op.

        Args:
            nodes (Sequence[Node]): Nodes to run.

        Returns:
            Sequence[Node]: Nodes after running.
        """
        output_nodes = []
        for node in nodes:
            value_dict = copy.deepcopy(node.value_dict)

            if "url" in value_dict:
                text = read_file(value_dict["url"])
            elif "filename" in value_dict:
                text = read_file(value_dict["filename"])
            else:
                raise ValueError("Expected url or filename param.")

            text = self._parse_html_from_element(text)
            output_nodes.append(
                Node(
                    name=self.unique_name(),
                    value_dict={"text": text},
                    prev_nodes=[node],
                )
            )
        return output_nodes

    def _is_container(self, tag_elem):
        pass

    def _parse_html_from_element(self, text: str) -> str:
        pass

    def _parse_html(self, text: str) -> str:
        pass


class ProcessHTMLOp(Op):

    def __call__(self, nodes: Sequence[Node]) -> Sequence[Node]:
        """Run Model Op.

        Args:
            nodes (Sequence[Node]): Nodes to run.

        Returns:
            Sequence[Node]: Nodes after running.
        """
        output_nodes = []
        for node in nodes:
            value_dict = copy.deepcopy(node.value_dict)
            text = value_dict["text"]
            text = text.strip()
            output_nodes.append(
                Node(
                    name=self.unique_name(),
                    value_dict={"text": text},
                    prev_nodes=[node],
                )
            )
        return output_nodes
