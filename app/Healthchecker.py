import urllib.request


def health_check():
    Response = urllib.request.urlopen("http://localhost:8080/health")
    print(Response.read())
    
    
    
    
    
health_check()    
   