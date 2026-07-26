import datetime
def cp(request):
    return({
        'blog_title':'MVT',
        'tag_line':'django',
        'time':datetime.datetime.now(),
    })