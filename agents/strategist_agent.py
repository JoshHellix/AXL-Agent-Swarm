import requests, json, time
from groq import Groq
from dotenv import load_dotenv
import os
import datetime

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

API_PORT = 9004

print("🎯 Strategist Agent ready...")

while True:
    try:
        r = requests.get(f"http://127.0.0.1:{API_PORT}/recv", timeout=5)
        if r.status_code == 200 and len(r.content) > 10:
            msg = json.loads(r.content.decode())
            if msg.get("type") == "analysis":
                print(f"🎯 [{datetime.datetime.now().strftime('%H:%M:%S')}] Received analysis from Analyst")

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "system", "content": "You are a veteran Web3 strategist. Provide clear, actionable insights."},
                              {"role": "user", "content": msg["content"]}],
                    temperature=0.7,
                    max_tokens=1200
                )
                final = response.choices[0].message.content

                # Print to terminal (you already see this)
                print("\n" + "="*80)
                print("🚀 ALPHA WAR ROOM - FINAL RECOMMENDATION")
                print("="*80)
                print(final)
                print("="*80 + "\n")

                # === FULL LOG FOR DASHBOARD ===
                with open("/home/hellix/axl-swarm/swarm_log.txt", "a") as f:
                    f.write(f"\n🎯 [{datetime.datetime.now().strftime('%H:%M:%S')}] STRATEGIST → FINAL ALPHA DELIVERED\n")
                    f.write("="*70 + "\n")
                    f.write(final + "\n")
                    f.write("="*70 + "\n\n")

    except:
        pass
    time.sleep(2)
