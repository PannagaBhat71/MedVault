from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.models import PatientProfile
from .models import MedicalDocument
from .forms import MedicalDocumentForm
from django.http import FileResponse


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