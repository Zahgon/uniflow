
import base64
import re
from typing import Sequence

from uniflow.node import Node
from uniflow.op.op import Op

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]
SPAM_LABEL = "Spam Email (AI Email Filter)"
NON_SPAM_LABEL = "Email (AI Email Filter)"


class GmailOp(Op):

    def __init__(
        self,
        name: str,
        credentials_path: str = "",
        token_path: str = "",
    ) -> None:
        """Gmail Filter Flow Constructor.

        Follow https://developers.google.com/gmail/api/quickstart/python to get credentials.json and token.json.

        Args:
            name (str): Op name.
            credentials_path (str): Path to google credentials.json.
            token_path (str): Path to google token.json.

        """
        try:
            from googleapiclient.discovery import (  # pylint: disable=import-outside-toplevel
                build,
            )
        except ModuleNotFoundError as exc:
            raise ModuleNotFoundError(
                "Please install below packages. You can use "
                "`pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib` "
                "to install it.",
            ) from exc

        credentials = self._create_token(credentials_path, token_path)
        self._service = build("gmail", "v1", credentials=credentials)
        self._create_label()

        super().__init__(name)

    def _create_token(self, credentials_path: str, token_path: str):
        pass

    def _create_label(self):
        pass

    def _get_email(self):
        pass

    def _get_plain_body(self, message):
        pass

    def _get_label_id(self, label_name: str):
        pass

    def _is_address_emailed(self, email_address: str):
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
            output = self._get_email()
            output_nodes.append(
                Node(
                    name=self.unique_name(),
                    value_dict=output,
                    prev_nodes=[node],
                )
            )
        return output_nodes
