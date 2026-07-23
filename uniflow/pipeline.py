
from typing import Any, List, Mapping

from uniflow.flow.client import ExtractClient, TransformClient
from uniflow.flow.config import PipelineConfig
from uniflow.op.prompt import Context


class MultiFlowsPipeline:

    def __init__(self, config: PipelineConfig) -> None:
        """MultiFlowsPipeline constructor

        Args:
            config (Dict[str, Any]): Config for the pipeline
        """
        self._config = config
        self._extract_client = ExtractClient(self._config.extract_config)
        self._transform_client = TransformClient(self._config.transform_config)

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass
