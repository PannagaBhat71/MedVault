import json
import urllib.error
import urllib.request
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.models import PatientProfile
from .models import MedicalDocument
from .forms import MedicalDocumentForm
from django.http import FileResponse, JsonResponse


def landing(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'document/landing.html')


@login_required
def dashboard(request):
    profile = PatientProfile.objects.filter(user=request.user).first()
    docs = MedicalDocument.objects.filter(owner=request.user)
    current_docs = docs.filter(is_current=True)
    outdated_docs = docs.filter(is_current=False)
    formats = {
        doc.file.name.rsplit('.', 1)[-1].upper()
        for doc in docs
        if doc.file and '.' in doc.file.name
    }
    return render(request, 'document/dashboard.html', {
        'profile': profile,
        'documents': docs,
        'current_docs': current_docs,
        'outdated_docs': outdated_docs,
        'total_count': docs.count(),
        'current_count': current_docs.count(),
        'outdated_count': outdated_docs.count(),
        'format_count': len(formats),
        'upload_form': MedicalDocumentForm(),
    })


@login_required
def upload_document(request):
    if request.method == 'POST':
        form = MedicalDocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.owner = request.user
            doc.save()
            return redirect('dashboard')
    else:
        form = MedicalDocumentForm()

    return render(request, 'document/upload.html', {'form': form})



@login_required
def toggle_document_status(request, pk):
    if request.method == 'POST':
        # owner=request.user ensures User A can never toggle User B's document!
        doc = get_object_or_404(MedicalDocument, pk=pk, owner=request.user)
        doc.is_current = not doc.is_current
        doc.save()
    return redirect('dashboard')

@login_required
def download_document(request, pk):
    doc = get_object_or_404(MedicalDocument, pk=pk, owner=request.user)
    return FileResponse(doc.file.open('rb'), as_attachment=False, filename=doc.file.name.split('/')[-1])


def _ask_groq(user_message, vault_context):
    """Call Groq's chat completions API with a strict non-diagnostic system prompt."""
    system_prompt = (
        "You are MedVault Assistant, a helpful medical record organizer and terminology helper. "
        "You help patients understand general medical terms, organize prescriptions/lab reports/scans, "
        "and distinguish current vs. outdated records. "
        "IMPORTANT: Never provide medical diagnoses, clinical interpretations, or treatment/dosage advice. "
        "Always advise consulting a qualified doctor for medical decisions. Keep replies concise.\n"
        f"User's vault summary: {vault_context}"
    )

    candidate_models = [
        'llama-3.3-70b-versatile',
        'llama-3.1-8b-instant',
        'openai/gpt-oss-20b',
    ]
    last_http_error = None

    for model_name in candidate_models:
        payload = json.dumps({
            'model': model_name,
            'messages': [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_message},
            ],
            'temperature': 0.4,
            'max_tokens': 400,
        }).encode('utf-8')

        req = urllib.request.Request(
            'https://api.groq.com/openai/v1/chat/completions',
            data=payload,
            headers={
                'Authorization': f'Bearer {settings.GROQ_API_KEY}',
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'User-Agent': 'curl/8.0.1',
            },
            method='POST',
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode('utf-8'))
            return data['choices'][0]['message']['content'].strip()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                last_http_error = exc
                continue
            raise

    raise last_http_error


@login_required
def chatbot_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    try:
        body = json.loads(request.body.decode('utf-8'))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({'error': 'Invalid JSON payload'}, status=400)

    message = (body.get('message') or '').strip()
    if not message:
        return JsonResponse({'error': 'Message cannot be empty'}, status=400)

    if not settings.GROQ_API_KEY:
        return JsonResponse({'error': 'Groq API key is not configured'}, status=503)

    docs = MedicalDocument.objects.filter(owner=request.user)[:10]
    if docs:
        vault_context = '; '.join(
            f"{d.title} ({d.get_category_display()}, {'Current' if d.is_current else 'Outdated'})"
            for d in docs
        )
    else:
        vault_context = 'No documents uploaded yet.'

    try:
        reply = _ask_groq(message, vault_context)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode('utf-8', errors='ignore')
        try:
            err_msg = json.loads(detail).get('error', {}).get('message') or detail
        except json.JSONDecodeError:
            err_msg = detail or f'HTTP {exc.code}'
        return JsonResponse({'error': f'Groq API error ({exc.code}): {err_msg}'}, status=502)
    except (urllib.error.URLError, KeyError, IndexError, TimeoutError) as exc:
        return JsonResponse({'error': f'Unable to reach Groq assistant: {exc}'}, status=502)

    return JsonResponse({'reply': reply})