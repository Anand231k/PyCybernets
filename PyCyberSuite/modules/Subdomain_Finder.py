import socket 

class SubdomainFinder:
    def  __init__(self):
        self.worldlist = ["www", "ftp","*" ,"password", "feedback", "mail", "document", "admin","login","ebdisk", "media","images","static","dev","stage","cpcontacts","test", "api" ]

    def enumarates (self, Domain):
        found = []
        for sub in self.worldlist:
            subdomain = sub + "." + Domain
            try:
                socket.gethostbyname(subdomain)
                found.append(subdomain)
            except: 
                pass 
            return found