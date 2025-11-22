from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .services import generate_mermaid_diagram

def index(request):
    return render(request, 'diagrams/index.html')

@csrf_exempt
def generate_diagram(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            prompt = data.get('prompt', '')
            diagram_type = data.get('diagram_type', 'flowchart')
            if not prompt:
                return JsonResponse({'error': 'Prompt is required'}, status=400)
            
            mermaid_code = generate_mermaid_diagram(prompt, diagram_type)
            return JsonResponse({'mermaid_code': mermaid_code})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Invalid request method'}, status=405)
