from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .models import Contact, Feedback
from .forms import ContactForm, FeedbackForm

def contact_list(request):
    contacts = Contact.objects.all().order_by('name')
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

def contact_detail(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return render(request, 'contacts/contact_detail.html', {'contact': contact})

def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            
            # Send email notification to admin
            subject = f'New Contact Added: {contact.name}'
            message = f'A new contact has been added to your system:\n\nName: {contact.name}\nEmail: {contact.email}\nPhone: {contact.phone}\nAddress: {contact.address}'
            from_email = settings.EMAIL_HOST_USER
            recipient_list = [settings.EMAIL_HOST_USER]  # Send to admin
            
            send_mail(subject, message, from_email, recipient_list)
            
            messages.success(request, 'Contact added successfully!')
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/contact_form.html', {'form': form})

def contact_edit(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contact updated successfully!')
            return redirect('contact_list')
    else:
        form = ContactForm(instance=contact)
    return render(request, 'contacts/contact_form.html', {'form': form})

def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        messages.success(request, 'Contact deleted successfully!')
        return redirect('contact_list')
    return render(request, 'contacts/contact_confirm_delete.html', {'contact': contact})

def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            
            # Send email to admin
            subject = f'Feedback Received: {feedback.subject}'
            message = f'You have received feedback from {feedback.name} ({feedback.email}):\n\n{feedback.message}'
            from_email = settings.EMAIL_HOST_USER
            recipient_list = [settings.EMAIL_HOST_USER]  # Send to admin
            
            send_mail(subject, message, from_email, recipient_list)
            
            messages.success(request, 'Thank you for your feedback!')
            return redirect('contact_list')
    else:
        form = FeedbackForm()
    return render(request, 'contacts/feedback.html', {'form': form})