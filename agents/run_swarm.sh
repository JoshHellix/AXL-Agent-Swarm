#!/bin/bash
echo "🚀 Starting Alpha War Room on AXL..."
source venv/bin/activate
python news_agent.py "$1"
