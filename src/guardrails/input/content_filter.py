##guardrail deterministico
from ..base import (BaseGuardrail, 
                    GuardrailResult, 
                    GuardrailAction)

from utils.logger import get_logger


logger = get_logger(__name__)

class ContentFilter(BaseGuardrail[str]):
    def __init__(self, max_len: int = 4000):
        self.max_len = max_len

    def evaluate(self, content: str) -> GuardrailResult[str]:

        logger.debug("Evaluating input content")


        if not content.strip():
            logger.debug("Empty query detected")
            return GuardrailResult(
                action=GuardrailAction.BLOCK,
                content=None,
                reason="EMPTY_QUERY"
            )

        if len(content) > self.max_len:
            logger.debug(f"Input length exceeded: {len(content)}")
            return GuardrailResult(
                action=GuardrailAction.BLOCK,
                content=None,
                reason="QUERY_TOO_LONG"
            )

        return GuardrailResult(
            action=GuardrailAction.ALLOW,
            content=content
        )