
import re
from collections import Counter
from typing import Any, Dict, List

from uniflow.op.model.constants import (
    AVERAGE_SCORE,
    MAJORITY_VOTE,
    RESPONSE,
    SAMPLES,
    SCORES,
    VOTES,
)
from uniflow.op.model.lm.model import JsonLmModel, LmModel
from uniflow.op.prompt import PromptTemplate


class LmRaterModel(LmModel):

    def __init__(
        self,
        prompt_template: PromptTemplate,
        model_config: Dict[str, Any],
        label2score: Dict[str, float],
    ) -> None:
        """LLM Rater Constructor.

        Args:
            prompt_template (PromptTemplate): Guided prompt template.
            model_config (Dict[str, Any]): Model config.
            label2score (Dict[str, float]): String to score mapping.
        """
        super().__init__(prompt_template, model_config)
        pattern = r"^[^A-Za-z]+|[^A-Za-z]+$"
        self._label2score = {
            re.sub(pattern, "", k).lower().lower(): float(v)
            for k, v in label2score.items()
        }
        self._score2label = {v: k for k, v in self._label2score.items()}

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass


class OpenAIJsonFormattedLLMRater(JsonLmModel):

    def __init__(
        self,
        prompt_template: PromptTemplate,
        model_config: Dict[str, Any],
        label2score: Dict[str, float],
    ) -> None:
        """Json Formatted LLM Rater Constructor.

        Args:
            prompt_template (PromptTemplate): Guided prompt template.
            model_config (Dict[str, Any]): Model config.
            label2score (Dict[str, float]): String to score mapping.
        """
        super().__init__(prompt_template, model_config)
        self._pattern = r"^[^A-Za-z]+|[^A-Za-z]+$"
        self._label2score = {
            re.sub(self._pattern, "", k).lower(): float(v)
            for k, v in label2score.items()
        }
        self._score2label = {v: k for k, v in self._label2score.items()}
        self._rater_key = None
        if prompt_template.few_shot_prompt:
            example_keys = list(prompt_template.few_shot_prompt[0].dict().keys())
            self._rater_key = example_keys[-1]

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass


class HuggingfaceJsonFormattedLLMRater(LmModel):

    def __init__(
        self,
        prompt_template: PromptTemplate,
        model_config: Dict[str, Any],
        label2score: Dict[str, float],
    ) -> None:
        """Json Formatted LLM Rater Constructor.

        Args:
            prompt_template (PromptTemplate): Guided prompt template.
            model_config (Dict[str, Any]): Model config.
            label2score (Dict[str, float]): String to score mapping.
        """
        super().__init__(prompt_template, model_config)
        self._pattern = r"^[^A-Za-z]+|[^A-Za-z]+$"
        self._label2score = {
            re.sub(self._pattern, "", k).lower(): float(v)
            for k, v in label2score.items()
        }
        self._score2label = {v: k for k, v in self._label2score.items()}
        self._rater_key = None
        if prompt_template.few_shot_prompt:
            example_keys = list(prompt_template.few_shot_prompt[0].dict().keys())
            self._rater_key = example_keys[-1]

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass
