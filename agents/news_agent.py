import requests, json, time, sys
from groq import Groq
from dotenv import load_dotenv
import os
import datetime

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

API_PORT = 9002
NEXT_PEER = "c0742a9fa80693da0dcaea7cb45d35e9a60ba3e5189025fcf17b2809932df7ad"

def send_to_analyst(content):
    url = f"http://127.0.0.1:{API_PORT}/send"
    headers = {"X-Destination-Peer-Id": NEXT_PEER, "Content-Type": "application/json"}
    payload = json.dumps({"from": "News", "type": "news_data", "content": content}).encode()
    requests.post(url, headers=headers, data=payload)

    with open("/home/hellix/axl-swarm/swarm_log.txt", "a") as f:
        query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "No query"
        f.write(f"🔍 [{datetime.datetime.now().strftime('%H:%M:%S')}] USER QUERY: {query}\n")
        f.write(f"📰 [{datetime.datetime.now().strftime('%H:%M:%S')}] NEWS → Sent research to Analyst\n\n")

def get_public_key():
    r = requests.get(f"http://127.0.0.1:{API_PORT}/topology")
    return r.json().get("our_public_key")

if __name__ == "__main__":
    my_key = get_public_key()
    print(f"📰 News Agent ready (Key: {my_key[:12]}...)")
    
    task = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Find latest Web3 AI trends and alpha opportunities"
    
    print("🔍 Gathering latest intelligence...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": "You are a sharp real-time crypto/Web3 AI researcher."},
                  {"role": "user", "content": task}],
        temperature=0.7,
        max_tokens=800
    )
    result = response.choices[0].message.content
    send_to_analyst(result)
    print("✅ News sent to Analyst via AXL")
