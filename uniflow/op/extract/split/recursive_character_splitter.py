
import copy
import re
from typing import Iterable, List, Sequence

import tiktoken

from uniflow.node import Node
from uniflow.op.op import Op


class RecursiveCharacterSplitter(Op):

    default_chunk_size = 1024
    default_chunk_overlap_size = 32
    default_separators = "\n\n|\n|. |.|, | |"
    default_splitting_mode = "char"

    def __init__(
        self,
        splitterConfig: dict,
        name: str = "recursive_character_splitter_op",
    ) -> None:
        """Recursive Splitter Op Constructor

        This has the effect of trying to keep all paragraphs (and then sentences, and then words) together
        as long as possible, as those would generically seem to be the strongest semantically related pieces of text.

        Args:
            name (str): Name of the op.
            chunk_size (int): Maximum size of chunks to return.
            chunk_overlap_size (int): Overlap in characters between chunks.
            separators (List[str]): Separators to use.
            splitting_mode (str): "char" for character count, "token" for token count. Defaults to "char".
            keep_separator (bool): Whether to keep the separator. Defaults to True.
            is_separator_regex (bool): Whether the separator is a regex. Defaults to False.
        """
        super().__init__(name)

        self._chunk_size = splitterConfig["max_chunk_size"] or self.default_chunk_size
        self._separators = (
            ("separators" in splitterConfig and splitterConfig["separators"])
            or self.default_separators
        ).split("|")
        print(f"Separators: {self._separators}")

        self._chunk_overlap_size = (
            "chunk_overlap_size" in splitterConfig
            and splitterConfig["chunk_overlap_size"]
        ) or self.default_chunk_overlap_size
        self._splitting_mode = (
            "splitting_mode" in splitterConfig and splitterConfig["splitting_mode"]
        ) or self.default_splitting_mode
        self._keep_separator = (
            True
            and ("keep_separator" in splitterConfig)
            and splitterConfig["keep_separator"]
        )
        self._is_separator_regex = (
            ("is_separator_regex" in splitterConfig)
            and splitterConfig["is_separator_regex"]
            or False
        )

        self._encoder = tiktoken.encoding_for_model(
            "gpt-3.5"
        )  # Setup encoder for token-based splitting

    def _get_length(self, text: str) -> int:
        pass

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
            text = self._recursive_splitter(text.strip(), self._separators)
            output_nodes.append(
                Node(
                    name=self.unique_name(),
                    value_dict={"text": text},
                    prev_nodes=[node],
                )
            )
        return output_nodes

    def _recursive_splitter(self, text: str, separators: List[str]) -> List[str]:
        pass

    def _merge_splits(self, splits: Iterable[str], separator: str) -> List[str]:
        pass
