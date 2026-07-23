
import copy
from typing import Any, Dict, List

from uniflow.op.model.abs_model import AbsModel
from uniflow.op.model.constants import ERROR, RESPONSE
from uniflow.op.prompt import Context


class MmModel(AbsModel):

    def _serialize(self, data: List[Context]) -> List[str]:
        pass

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass
