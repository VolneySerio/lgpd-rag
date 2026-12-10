from typing import TypeVar, Sequence

from .base import (
    BaseGuardrail,
    GuardrailAction,
    GuardrailBlocked,
    ContextData,
    OutputData
)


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

            result = guard.evaluate(content)

            if result.action == GuardrailAction.BLOCK:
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