
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Announcement, Comment
from .forms import post_form, comment_form


# Admin-only permission
class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):

    def test_func(self):
        return self.request.user.is_staff


# ANNOUNCEMENTS

# Public homepage: students can see announcements
class index_view(ListView):
    model = Announcement
    template_name = 'index.html'
    ordering = ['-id']


# Admin only: add announcement
class addPost_view(StaffRequiredMixin, CreateView):
    model = Announcement
    form_class = post_form
    template_name = 'Announcement/add_post.html'


# Admin only: view individual announcement details
class viewPost_view(StaffRequiredMixin, DetailView):
    model = Announcement
    template_name = 'Announcement/view_post.html'


# Admin only: edit announcement
class updatePost_view(StaffRequiredMixin, UpdateView):
    model = Announcement
    form_class = post_form
    template_name = 'Announcement/update_post.html'


# Admin only: delete announcement
class deletePost_view(StaffRequiredMixin, DeleteView):
    model = Announcement
    template_name = 'Announcement/delete_post.html'
    success_url = reverse_lazy('index')


# COMMENTS

# Public: students can comment without logging in
class addComment_view(CreateView):
    model = Comment
    form_class = comment_form
    template_name = 'Comment/add_comment.html'

    def form_valid(self, form):
        form.instance.post_id = self.kwargs['pk']
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            'index'
        )
