import requests
from opentelemetry import trace

tracer = trace.get_tracer(__name__)

class ExternalCallView(APIView):
    def get(self, request):
        with tracer.start_as_current_span("external-api-call"):
            response = requests.get("https://httpbin.org/get")
        return Response({"external": response.json()})
