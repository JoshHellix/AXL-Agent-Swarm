# 🚀 AXL Swarm — Alpha War Room

**Decentralized Multi-Agent Intelligence System** built on **Gensyn AXL**

## Overview

A hackathon project demonstrating 3 autonomous AI agents that collaborate **peer-to-peer** using Gensyn's Agent eXchange Layer (AXL) — no central server, fully encrypted.

Agents research, analyze, and deliver actionable Web3/AI alpha after a single user input.

## Agents

- **News Researcher** — Gathers real-time information
- **Analyst** — Processes data, identifies signals and risks
- **Strategist** — Synthesizes everything into clear recommendations

## Features

- Real peer-to-peer communication via AXL
- Separate processes/nodes (meets hackathon requirements)
- Encrypted messaging
- Streamlit dashboard for live monitoring
- Easy to run and demo

## How to Run

1. Start 3 AXL nodes (separate terminals)
2. Start Analyst and Strategist agents
3. Start dashboard (`streamlit run dashboard.py`)
4. Give a task: `python3 news_agent.py "Your query here"`

## Demo Flow

User inputs a query → News Agent researches → Sends via AXL → Analyst processes → Sends via AXL → Strategist delivers final alpha.

## Tech Stack

- Gensyn AXL (core communication)
- Groq (LLM)
- Python + Streamlit

## Why This Wins

- Strong AXL integration (real P2P, separate nodes)
- Meaningful utility: decentralized intelligence swarm
- Working prototype with live dashboard
- Clear documentation and easy demo

**Built for Gensyn AXL Hackathon**

