
import copy
import json
from typing import Any, Dict, List

from uniflow.op.model.abs_model import AbsModel
from uniflow.op.model.constants import ERROR, ERROR_CONTEXT, ERROR_LIST, RESPONSE
from uniflow.op.prompt import Context

OUTPUT_SCHEMA_GUIDE = "Ensure the response is in json."


class LmModel(AbsModel):

    def _serialize(self, data: List[Context]) -> List[str]:
        pass

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass


class JsonLmModel(AbsModel):

    def _serialize(self, data: List[Context]) -> List[str]:
        pass

    def _deserialize(self, data: List[str]) -> List[Dict[str, Any]]:
        pass
