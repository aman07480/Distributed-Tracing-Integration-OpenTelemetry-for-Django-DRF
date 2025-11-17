from rest_framework.views import APIView
from rest_framework.response import Response
from opentelemetry import trace

tracer = trace.get_tracer(__name__)

class DemoTraceView(APIView):
    def get(self, request):
        with tracer.start_as_current_span("fetch-user-data"):
            data = {
                "message": "Distributed tracing active!",
                "user": str(request.user)
            }
        return Response(data)
