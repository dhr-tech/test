import requests
from requests.auth import HTTPBasicAuth
from getpass import getpass

xe_url = "https://192.168.111.154/restconf/data/ietf-interfaces:interfaces"
#xe_url = "https://192.168.111.154/restconf/data/ietf-yang-library:modules-state"
#xe_url = "https://192.168.111.154/restconf/data/Cisco-IOS-XE-native:native"


xe_header = {"Accept":"application/yang-data+json"}
xe_auth = HTTPBasicAuth(username='cisco', password='cisco')

int_data = requests.get(xe_url, auth=xe_auth, headers=xe_header, verify=False)
#int_data = requests.get(xe_url, auth=xe_auth, verify=False)
print (int_data.status_code)
print(int_data.text)
my_file = open("../xe_output.txt.txt", "w")
my_file.write(int_data.text)
my_file.close()
print ("babi mewmew")