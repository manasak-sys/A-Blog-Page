# blog_project/context_processors.py
import datetime

def site_info(request):
    return {
        'site_name': 'My Awesome Blog',
        'current_year': datetime.date.today().year
    }