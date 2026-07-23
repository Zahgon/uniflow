
import traceback
from concurrent import futures
from queue import Queue
from typing import Any, Dict, List, Mapping, Tuple

from tqdm.auto import tqdm

from uniflow.constants import EXTRACT, RATER, TRANSFORM
from uniflow.flow.config import ExtractConfig, RaterConfig, TransformConfig
from uniflow.flow.flow_factory import FlowFactory
from uniflow.op.op import OpScope



class ExtractServer:

    def __init__(self, config: Dict[str, Any]) -> None:
        """Server constructor

        Args:
            config (Flow): Flow class to run
            num_thread (int, optional): Number of threads to run the flow. Defaults to 1.
        """
        self._config = ExtractConfig(**config)
        self._flow_cls = FlowFactory.get(self._config.flow_name, flow_type=EXTRACT)
        self._num_thread = self._config.num_thread
        self._flow_queue = Queue(self._num_thread)

        kwargs = {}
        if self._config.model_config:
            kwargs["model_config"] = self._config.model_config
        if self._config.splitter_config:
            kwargs["splitter_config"] = self._config.splitter_config
        if self._config.post_extract_fn:
            kwargs["post_extract_fn"] = self._config.post_extract_fn
        if self._config.credentials_path:
            kwargs["credentials_path"] = self._config.credentials_path
        if self._config.token_path:
            kwargs["token_path"] = self._config.token_path
        for i in range(self._num_thread):
            with OpScope(name="thread_" + str(i)):
                self._flow_queue.put(self._flow_cls(**kwargs))

    def _run_flow(
        self, input_list: Mapping[str, Any], index: int
    ) -> Tuple[int, Mapping[str, Any]]:
        pass

    def _run_flow_wrapper(
        self, input_list: Mapping[str, Any], i: int
    ) -> Tuple[int, Mapping[str, Any]]:
        pass

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass

    def async_run(self):
        pass




class TransformServer:

    def __init__(self, config: Dict[str, Any]) -> None:
        """Server constructor

        Args:
            config (Flow): Flow class to run
            num_thread (int, optional): Number of threads to run the flow. Defaults to 1.
        """
        self._config = TransformConfig(**config)

        self._flow_cls = FlowFactory.get(self._config.flow_name, flow_type=TRANSFORM)
        self._num_thread = self._config.num_thread
        self._flow_queue = Queue(self._num_thread)
        for i in range(self._num_thread):
            with OpScope(name="thread_" + str(i)):
                self._flow_queue.put(
                    self._flow_cls(
                        self._config.prompt_template,
                        self._config.model_config,
                    )
                )

    def _run_flow(
        self, input_list: Mapping[str, Any], index: int
    ) -> Tuple[int, Mapping[str, Any]]:
        pass

    def _run_flow_wrapper(
        self, input_list: Mapping[str, Any], i: int
    ) -> Tuple[int, Mapping[str, Any]]:
        pass

    def _divide_data_into_batches(
        self, input_list: List[Mapping[str, Any]]
    ) -> List[Mapping[str, Any]]:
        pass

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass

    def async_run(self):
        pass




class RaterServer:

    def __init__(self, config: Dict[str, Any]) -> None:
        """Server constructor

        Args:
            config (Flow): Flow class to run
            num_thread (int, optional): Number of threads to run the flow. Defaults to 1.
        """
        self._config = RaterConfig(**config)

        self._flow_cls = FlowFactory.get(self._config.flow_name, flow_type=RATER)
        self._num_thread = self._config.num_thread
        self._flow_queue = Queue(self._num_thread)
        print(self._config)
        for i in range(self._num_thread):
            with OpScope(name="thread_" + str(i)):
                self._flow_queue.put(
                    self._flow_cls(
                        self._config.prompt_template,
                        self._config.model_config,
                        self._config.label2score,
                    )
                )

    def _run_flow(
        self, input_list: Mapping[str, Any], index: int
    ) -> Tuple[int, Mapping[str, Any]]:
        pass

    def _run_flow_wrapper(
        self, input_list: Mapping[str, Any], i: int
    ) -> Tuple[int, Mapping[str, Any]]:
        pass

    def _divide_data_into_batches(
        self, input_list: List[Mapping[str, Any]]
    ) -> List[Mapping[str, Any]]:
        pass

    def run(self, input_list: List[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
        pass

    def async_run(self):
        pass
