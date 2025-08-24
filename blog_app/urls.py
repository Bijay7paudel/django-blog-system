from django.urls import path
from blog_app import views

urlpatterns = [
    path("", views.PostListView.as_view(), name="post-list"),
    path("post-detail/<int:pk>/", views.PostDetailView.as_view(), name="post-detail"),
    path("post-create/create/", views.PostCreateView.as_view(), name="post-create"),
    path("post-update/<int:pk>/update/", views.PostUpdateView.as_view(), name="post-update"),
    path("post-delete/<int:pk>/delete/", views.PostDeleteView.as_view(), name="post-delete"),
    path("draft-list/", views.DraftListView.as_view(), name="draft-list"),
    path("draft-detail/<int:pk>/", views.DraftDetailView.as_view(), name="draft-detail"),
    path("draft-publish/<int:pk>/publish/", views.DraftPublishView.as_view(), name="draft-publish"),
]
