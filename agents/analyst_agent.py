import requests, json, time
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

API_PORT = 9003
NEXT_PEER = "8202d3b61f2890cb9b717065f8a88ee11a83c5ceb87df7cffce3a4395bf9250d"

def send_to_strategist(content):
    print("🔄 Analyst is trying to SEND to Strategist...")
    url = f"http://127.0.0.1:{API_PORT}/send"
    headers = {"X-Destination-Peer-Id": NEXT_PEER, "Content-Type": "application/json"}
    payload = json.dumps({"from": "Analyst", "type": "analysis", "content": content}).encode()
    
    try:
        r = requests.post(url, headers=headers, data=payload, timeout=10)
        print(f"✅ Analyst sent to Strategist | Status: {r.status_code}")
    except Exception as e:
        print(f"❌ Send failed: {e}")

while True:
    try:
        r = requests.get(f"http://127.0.0.1:{API_PORT}/recv", timeout=5)
        if r.status_code == 200 and len(r.content) > 10:
            raw = r.content.decode()
            print(f"📥 Analyst received raw data: {raw[:200]}...")
            
            msg = json.loads(raw)
            if msg.get("type") == "news_data":
                print("📊 Analyst received news from News Agent")
                
                # Process with Groq
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "system", "content": "You are a sharp Web3 AI analyst. Extract key signals, risks, and opportunities."},
                              {"role": "user", "content": msg["content"]}],
                    temperature=0.7,
                    max_tokens=700
                )
                analysis = response.choices[0].message.content
                
                print("🤖 Analyst finished analysis, forwarding to Strategist...")
                send_to_strategist(analysis)
    except Exception as e:
        # print(f"Polling...")   # comment out to reduce noise
        pass
    
    time.sleep(2)

with open("/home/hellix/axl-swarm/swarm_log.txt", "a") as f:
    f.write(f"📊 [{datetime.datetime.now().strftime('%H:%M:%S')}] ANALYST → Received news & Sent analysis to Strategist\n")

with open("/home/hellix/axl-swarm/swarm_log.txt", "a") as f:
    f.write(f"📊 [{datetime.datetime.now().strftime('%H:%M:%S')}] ANALYST → Received research & Sent analysis to Strategist\n\n")
