
from contextvars import ContextVar, Token
from uuid import UUID


# Current execution context
current_trace_id: ContextVar[UUID | None] = ContextVar(
    "current_trace_id",
    default=None
)

current_span_id: ContextVar[UUID | None] = ContextVar(
    "current_span_id",
    default=None
)


def set_trace_context(trace_id: UUID) -> Token:
    """Establish the trace context."""
    return current_trace_id.set(trace_id)


def set_span_context(span_id: UUID) -> Token:
    """Establish the current span context."""
    return current_span_id.set(span_id)


def get_trace_id() -> UUID | None:
    return current_trace_id.get()


def get_span_id() -> UUID | None:
    return current_span_id.get()


def reset_trace_context(token: Token) -> None:
    """Restore the previous trace context."""
    current_trace_id.reset(token)


def reset_span_context(token: Token) -> None:
    """Restore the previous span context."""
    current_span_id.reset(token)
