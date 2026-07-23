import hashlib
import os
import zipfile
from typing import Dict, List, Union

import requests
import torch
from tqdm import tqdm
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer

try:
    from transformers_neuronx import constants
    from transformers_neuronx.config import NeuronConfig
    from transformers_neuronx.generation_utils import HuggingFaceGenerationModelAdapter
    from transformers_neuronx.mistral.model import MistralForSampling
    from transformers_neuronx.module import save_pretrained_split
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "Please install transformers_neuronx."
        "You can use `pip install transformers-neuronx --extra-index-url=https://pip.repos.neuron.amazonaws.com` to install it."
    ) from exc


class Neuron:

    neuron_model_config: Dict[str, Dict[int, Dict[int, List[Union[str, str]]]]] = {
        "mistralai/Mistral-7B-Instruct-v0.2": {
            1: {
                8192: [
                    "https://cambioml-neuron-cache.s3.us-west-2.amazonaws.com/transformers_neuronx/Mistral-7B-Instruct-v0.2_tp2-bz1-8192.zip",
                    "367aa7db73c1f82b5add0ad5c97d7a77",
                ]
            },
            2: {
                4096: [
                    "https://cambioml-neuron-cache.s3.us-west-2.amazonaws.com/transformers_neuronx/Mistral-7B-Instruct-v0.2_tp2-bz2-4096.zip",
                    "f2f07a6d6b05e39b7e9d94cd6c95fb96",
                ]
            },
            4: {
                2048: [
                    "https://cambioml-neuron-cache.s3.us-west-2.amazonaws.com/transformers_neuronx/Mistral-7B-Instruct-v0.2_tp2-bz4-2048.zip",
                    "1c62a06d6f25c2241b72b95e00ededfb",
                ]
            },
            8: {
                1024: [
                    "https://cambioml-neuron-cache.s3.us-west-2.amazonaws.com/transformers_neuronx/Mistral-7B-Instruct-v0.2_tp2-bz8-1024.zip",
                    "10b481c5b2f1e3054ca092027443b1a2",
                ]
            },
        }
    }
    instance_type_dict: Dict[str, int] = {
        "inf2.xlarge": 2,
        "inf2.8xlarge": 2,
        "inf2.24xlarge": 12,
        "inf2.48xlarge": 24,
    }

    @staticmethod
    def get_instance_type() -> str:
        pass

    @staticmethod
    def verify_md5(file_path: str, expected_md5: str) -> bool:
        pass

    @staticmethod
    def download_and_unzip(url: str, expected_md5: str) -> str:
        pass

    @staticmethod
    def split_neuron_model(model_name: str) -> str:
        pass

    @staticmethod
    def get_neuron_model(model_name: str, batch_size: int):
        pass

    @staticmethod
    def batch_list(lst: List, batch_size: int) -> List[List]:
        pass

    @staticmethod
    def neuron_infer(
        text_list: List[str], model, tokenizer, max_new_tokens, batch_size
    ) -> List[Dict[str, str]]:
        pass
