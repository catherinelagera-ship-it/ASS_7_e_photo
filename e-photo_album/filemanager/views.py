from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import VaultFile
from .forms import VaultFileForm, CustomUserCreationForm


class FileListView(LoginRequiredMixin, ListView):
    model = VaultFile
    template_name = 'filemanager/file_list.html'
    context_object_name = 'files'

    def get_queryset(self):
        # Only show current user's files
        return VaultFile.objects.filter(user=self.request.user)


class FileUploadView(LoginRequiredMixin, CreateView):
    model = VaultFile
    form_class = VaultFileForm
    template_name = 'filemanager/file_upload.html'
    success_url = reverse_lazy('file-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')


class FileUpdateView(LoginRequiredMixin, UpdateView):
    model = VaultFile
    form_class = VaultFileForm
    template_name = 'filemanager/file_upload.html'
    success_url = reverse_lazy('file-list')

    def get_queryset(self):
        return VaultFile.objects.filter(user=self.request.user)


class FileDeleteView(LoginRequiredMixin, DeleteView):
    model = VaultFile
    template_name = 'filemanager/file_confirm_delete.html'
    success_url = reverse_lazy('file-list')

    def get_queryset(self):
        return VaultFile.objects.filter(user=self.request.user)


class FileDetailView(LoginRequiredMixin, DetailView):
    model = VaultFile
    template_name = 'filemanager/file_detail.html'
    context_object_name = 'file'

    def get_queryset(self):
        # 🔐 IMPORTANT: prevents users from accessing other users' files
        return VaultFile.objects.filter(user=self.request.user)

