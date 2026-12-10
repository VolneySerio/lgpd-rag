from typing import TypeVar, Sequence

from .base import (
    BaseGuardrail,
    GuardrailAction,
    GuardrailBlocked,
    ContextData,
    OutputData
)
from time import perf_counter
from utils.logger import get_logger

logger = get_logger(__name__)

T = TypeVar("T")


class GuardrailPipeline:

    def __init__(
        self,
        input_guards: Sequence[BaseGuardrail[str]],
        context_guards: Sequence[BaseGuardrail[ContextData]],
        output_guards: Sequence[BaseGuardrail[OutputData]]
    ):
        self.input_guards = list(input_guards)
        self.context_guards = list(context_guards)
        self.output_guards = list(output_guards)

    def _run(
        self,
        content: T,
        guards: Sequence[BaseGuardrail[T]]
    ) -> T:

        for guard in guards:

            #aqui eu tive que dropar, pai amado tenho que estudar um nivel extra de python depois de hoje
            guard_name = type(guard).__name__
            
            start = perf_counter()

            try:
                result = guard.evaluate(content)

            except Exception:
                logger.error(
                    f"Guardrail execution failed: {guard_name}"
                )
                raise

            elapsed = (perf_counter() - start) * 1000

            logger.info(
                f"Guardrail={guard_name} "
                f"Action={result.action.value} "
                f"Latency={elapsed:.2f}ms"
            )

            if result.action == GuardrailAction.BLOCK:

                logger.warning(
                    f"Request blocked by {guard_name} "
                    f"Reason={result.reason}"
                )

                raise GuardrailBlocked(result.reason)

            if result.content is None:
                raise RuntimeError("Invalid guardrail result")

            content = result.content

        return content

    def validate_input(self, query: str) -> str:
        return self._run(query, self.input_guards)

    def validate_context(self, context: ContextData) -> ContextData:
        return self._run(context, self.context_guards)

    def validate_output(self, output: OutputData) -> OutputData:
        return self._run(output, self.output_guards)