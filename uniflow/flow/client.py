
from dataclasses import asdict, is_dataclass
from typing import Any, List, Mapping

import tiktoken

from uniflow.flow.config import ExtractConfig, RaterConfig, TransformConfig
from uniflow.flow.server import ExtractServer, RaterServer, TransformServer
from uniflow.node import Node
from uniflow.op.extract.split.recursive_character_splitter import (
    RecursiveCharacterSplitter,
)
from uniflow.op.prompt import Context


def dataclass_to_dict(dataclass_instance):
    pass


class ExtractClient:

    def __init__(self, config: ExtractConfig) -> None:
        """Client constructor

        Args:
            config (Config): Config for the flow

        """
        self._config = config
        self._server = ExtractServer(dataclass_to_dict(self._config))

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass

    def async_run(self) -> None:
        pass


class TransformClient:

    def __init__(self, config: TransformConfig) -> None:
        """Client constructor

        Args:
            config (Config): Config for the flow

        """
        self._config = config
        self._server = TransformServer(asdict(self._config))
        self._encoder = tiktoken.encoding_for_model("gpt-3.5")
        self._token_size_limit = 4096  # Define the token size limitation

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass

    def async_run(self) -> None:
        pass


class RaterClient:

    def __init__(self, config: RaterConfig) -> None:
        """Client constructor

        Args:
            config (Config): Config for the flow

        """
        self._config = config
        self._server = RaterServer(asdict(self._config))

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass

    def async_run(self) -> None:
        pass
