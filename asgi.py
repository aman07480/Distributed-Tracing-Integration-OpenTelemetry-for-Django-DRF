from .tracing import provider
from opentelemetry.sdk.trace import set_tracer_provider

set_tracer_provider(provider)
