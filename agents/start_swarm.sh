#!/bin/bash
echo "🚀 Starting AXL Alpha War Room..."

# Create log file
echo "=== AXL Alpha War Room Log Started ===" > /home/hellix/axl-swarm/swarm_log.txt

echo "Starting Analyst Agent..."
gnome-terminal -- bash -c "cd ~/axl-swarm/agents && source venv/bin/activate && python analyst_agent.py; exec bash" &

echo "Starting Strategist Agent..."
gnome-terminal -- bash -c "cd ~/axl-swarm/agents && source venv/bin/activate && python strategist_agent.py; exec bash" &

sleep 3

echo "News Agent ready. Type your query below:"
read -p "Query: " query
python news_agent.py "$query"
