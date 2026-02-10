from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact
from .forms import ContactForm

# Add Contact
def home(request):
    return render(request,'home.html')

def contact_add(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():  # Validation from forms.py
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone = form.cleaned_data['phone']
            Contact.objects.create(name=name, email=email, phone=phone)
            messages.success(request, "Contact added successfully")
            return redirect('contact_list')
        else:
            messages.error(request, "Please correct the errors below")
    else:
        form = ContactForm()
    return render(request, 'add.html', {'form': form})

# List Contacts
def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'list.html', {'contacts': contacts})

# Edit Contact
def contact_edit(request, pk):
    contact = Contact.objects.get(id=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact.name = form.cleaned_data['name']
            contact.email = form.cleaned_data['email']
            contact.phone = form.cleaned_data['phone']
            contact.save()
            messages.success(request, "Contact updated successfully")
            return redirect('contact_list')
        else:
            messages.error(request, "Please correct the errors below")
    else:
        form = ContactForm(initial={
            'name': contact.name,
            'email': contact.email,
            'phone': contact.phone,
        })
    return render(request, 'edit.html', {'form': form})

# Delete Contact
def contact_delete(request, pk):
    contact = Contact.objects.get(id=pk)
    if request.method == 'POST':
        contact.delete()
        messages.success(request, "Contact deleted successfully")
        return redirect('contact_list')
    return render(request,'delete.html')


