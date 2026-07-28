from django import forms
from django.conf import settings
from django.contrib import admin, messages
from django.core.mail import EmailMessage
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import path, reverse
from django.utils import timezone
from django.utils.html import format_html

from .models import ContactMessage
from .utils import ascii_safe


class ReplyForm(forms.Form):
    subject = forms.CharField(label='Subiect', max_length=200)
    reply_text = forms.CharField(label='Mesaj', widget=forms.Textarea(attrs={'rows': 8}))


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'resolved', 'replied_at', 'reply_action')
    list_editable = ('resolved',)
    list_filter = ('resolved', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at', 'reply_text', 'replied_at')

    def get_urls(self):
        custom_urls = [
            path(
                '<int:pk>/raspunde/',
                self.admin_site.admin_view(self.reply_view),
                name='contact_contactmessage_reply',
            ),
        ]
        return custom_urls + super().get_urls()

    @admin.display(description='Raspunde')
    def reply_action(self, obj):
        url = reverse('admin:contact_contactmessage_reply', args=[obj.pk])
        label = 'Retrimite raspuns' if obj.replied_at else 'Raspunde'
        return format_html('<a class="button" href="{}">{}</a>', url, label)

    def reply_view(self, request, pk):
        contact_message = get_object_or_404(ContactMessage, pk=pk)

        if request.method == 'POST':
            form = ReplyForm(request.POST)
            if form.is_valid():
                self._send_reply(contact_message, form.cleaned_data['subject'], form.cleaned_data['reply_text'])
                contact_message.reply_text = form.cleaned_data['reply_text']
                contact_message.replied_at = timezone.now()
                contact_message.resolved = True
                contact_message.save()
                messages.success(request, f'Raspunsul a fost trimis catre {contact_message.email}.')
                return redirect('admin:contact_contactmessage_changelist')
        else:
            default_subject = f"Re: {contact_message.subject}" if contact_message.subject else 'Raspuns de la Pizzashop'
            form = ReplyForm(initial={
                'subject': default_subject,
                'reply_text': contact_message.reply_text,
            })

        context = {
            **self.admin_site.each_context(request),
            'title': f'Raspunde catre {contact_message.name}',
            'contact_message': contact_message,
            'form': form,
            'opts': self.model._meta,
        }
        return render(request, 'admin/contact/contactmessage/reply.html', context)

    def _send_reply(self, contact_message, subject, reply_text):
        from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', '') or getattr(settings, 'EMAIL_HOST_USER', '') or None
        email = EmailMessage(
            ascii_safe(subject),
            ascii_safe(reply_text),
            from_email,
            [contact_message.email],
        )
        email.encoding = 'us-ascii'
        email.send(fail_silently=False)
