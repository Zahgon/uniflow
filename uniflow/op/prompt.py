
import logging
from typing import Any, Dict

from pydantic import BaseModel, ConfigDict, Field, conlist

logger = logging.getLogger(__name__)

python_to_json_types = {
    "dict": "object",
    "list": "array",
    "tuple": "array",
    "str": "string",
    "int": "number",
    "float": "number",
    "bool": "boolean",
    "None": "null",
}


class Context(BaseModel):

    model_config = ConfigDict(extra="allow")

    def get_custom_schema(self) -> Dict[str, Any]:
        pass


class PromptTemplate(BaseModel):

    instruction: str = Field(..., min_length=0)

    few_shot_prompt: conlist(Context) = Field([])

    model_config = ConfigDict(extra="forbid")
