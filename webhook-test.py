try:
    import requests
except Exception:
    requests = None

WEBHOOK_URL = "put your webhook url here"

data = {"content": "webhook works"}

if requests:
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print("webhook sent successfully")
    else:
        print(f"failed to send webhook: {response.status_code}")
        print(response.text)
else:
    import json
    from urllib import request, error

    req = request.Request(WEBHOOK_URL, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
    try:
        with request.urlopen(req) as resp:
            if resp.getcode() == 204:
                print("webhook sent successfully")
            else:
                print(f"failed to send webhook: {resp.getcode()}")
                print(resp.read().decode())
    except error.HTTPError as e:
        print(f"failed to send webhook: {e.code}")
        try:
            print(e.read().decode())
        except Exception:
            print("failed to decode error response")