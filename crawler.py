from http.client import responses

# SCP branch initiated

import requests

def request(url):
    try:
        return requests.get('http://' + url)
    except:
        pass
#DO NOT USE A REAL WEBSITE FOR THIS AS WE DON'T HAVE PERMISSION TO PENTEST AGAINST REAL SITES
target_url = '.com'

# with open('./subdomains-wodlist.txt', 'r') as wordlist_file:
#     for line in wordlist_file:
#         test_url = line.strip()+'.'+target_url
#         response = request(test_url)
#         if response:
#             print("This url exists " + test_url)

with open('./files-and-dirs-wordlist.txt', 'r') as wordlist_file:
    for line in wordlist_file:
        test_url = target_url+'/'+line.strip()
        response = request(test_url)
        if response:
            print("This url exists " + test_url)

