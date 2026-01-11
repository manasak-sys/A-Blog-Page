# blog/views.py

from django.shortcuts import render

# --- SAMPLE DATA (Step 3) ---
posts = [
    {
        'id': 1,
        'title': 'First Post: Introduction to Django',
        'content': 'Django is a high-level Python Web framework that encourages rapid development and clean, pragmatic design. This is the full content of the first post.',
        'date_posted': 'October 1, 2025',
        'author': 'Jane Doe'
    },
    {
        'id': 2,
        'title': 'Styling with CSS and Static Files',
        'content': 'Learn how to properly configure static files in your Django project for CSS, JavaScript, and images. This is the full content of the second post.',
        'date_posted': 'October 15, 2025',
        'author': 'John Smith'
    },
]

# --- HOME VIEW (Step 8) ---
def home(request):
    context = {
        'posts': posts
    }
    return render(request, 'blog/home.html', context)


# --- POST DETAIL VIEW (Step 11 - Single Post) ---
def post_detail(request, id):
    # Find the post with the matching 'id'
    post = next((p for p in posts if p['id'] == id), None)

    if post is None:
        return render(request, 'blog/home.html', {'message': 'Post not found!'})

    context = {
        'post': post
    }
    return render(request, 'blog/post_detail.html', context)