import datetime

class RequestLoggingMidllewarer:
    def __init__(self, get_response):
        self.get_reponse = get_response
    
    def __call__(self, request):
        print("Page Load Time : ",datetime.datetime.now())
        response = self.get_reponse(request)
        return response