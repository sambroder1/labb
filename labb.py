### Laboration

# API http://10.3.10.104:3000

# "/api/token",
#    "/api/verify",
#    "/api/flag",
#    "/openapi.json",
#    "/docs"

# Supply the token in the Authorization: Bearer <token> header.

# FLAG{automation_beats_manual}

import requests

def get_intro():
    try:
        url = "http://10.3.10.104:3000/"
        response = requests.get(url)

        print(f"Intro Status code: {response.status_code}")
        print(response.json())
    except Exception as e:
        print("Error i get_intro()", e)



def post_token():
    try:
        url = "http://10.3.10.104:3000/api/token"
        response = requests.post(url)

        print(f"POST Token Status code: {response.status_code}")
        tokendata = response.json()
        print(tokendata)
        return tokendata["token"]
    except Exception as e:
        print("Error i post_token()", e)
        return None


def post_verify(token):
    try:
        url = "http://10.3.10.104:3000/api/verify"
        headers = {"Authorization": f"Bearer {token}"}

        response = requests.post(url, headers=headers)
        print(f"Verify Token Status code: {response.status_code}")
        verifydata = response.json()
        print(verifydata)
        
        return verifydata["secret"]
    except Exception as e:
        print("Error i post_verify()", e)
        return None


def post_flag(token, secret):
    try:
        url = "http://10.3.10.104:3000/api/flag"
        headers = {"Authorization": f"Bearer {token}"}
        secret_payload = {
    "secret": secret
    }

        response = requests.post(url, headers=headers, json=secret_payload)
        print(f"POST Flag & Secret Status code: {response.status_code}")
        flagdata = response.json()
        print(flagdata)
    except Exception as e:
        print("Error i post_flag()", e)


get_intro()

# Ny Körning
token = post_token()
if token:
    secret = post_verify(token)
    if secret:
        post_flag(token, secret)

# Gammal Körning
#token = post_token()
#secret = post_verify(token)
#post_flag(token, secret)

