
import logging
from typing import Any, Dict, List

from uniflow.op.model.abs_model import AbsModel
from uniflow.op.model.constants import ERROR, RESPONSE

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class CvModel(AbsModel):

    def __init__(
        self,
        model_config: Dict[str, Any],
    ) -> None:
        """Initialize Preprocess Model class.

        Args:
            model_config (Dict[str, Any]): Model config.
        """
        super().__init__(prompt_template=None, model_config=model_config)

    def _serialize(self, data: List[Dict[str, Any]]) -> List[str]:
        pass

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass
