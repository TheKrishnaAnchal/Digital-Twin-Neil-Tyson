🌌 Digital Twin: Neil deGrasse Tyson
AIMS DTU Summer Project 2026 — Advanced Agent Architecture
This repository contains the production framework for a conversational Digital Twin of astrophysicist Neil deGrasse Tyson. Built using Gemini 2.5 Flash, the system moves beyond basic API wrappers by implementing a localized Retrieval-Augmented Generation (RAG) pipeline, a dual-tier state retention engine, and a live tracking chronological mindmap dashboard.

The objective is to accurately mimic not just the scientist's domain knowledge, but his unique cognitive reasoning style, structural teaching methodologies, and high-energy communication cadence without experiencing semantic drift or timeline anachronisms.

🛠️ System Architecture & Data Flow
The following visual map illustrates how user queries intercept localized vector storage layers and short-term buffers before executing inference through the Gemini engine:

<img width="1692" height="930" alt="image" src="https://github.com/user-attachments/assets/5bd106b1-334c-4556-9e14-5eab8fca136e" />


🔬 Core Engineering Concepts & Implementation
1. Localized Vector Grounding (RAG Pipeline)
The Component: Persistent ChromaDB Vector Store instance.

The Execution: Document ingestion (ingest.py) parses raw interview transcripts, textbook paragraphs, and lecture files, splitting text into clean semantic paragraph blocks. Embeddings are generated locally via a downstream sentence-transformer pipeline, removing third-party API dependencies.

The Architecture Choice: Rather than routing data through cloud embedding endpoints which introduce latency bottlenecks and runtime rate limits, executing queries against a local database guarantees sub-millisecond context retrieval. This ensures the twin cites real arguments instead of inventing facts.

2. Dual-Tier State Isolation (Memory Engine)
Short-Term Horizon: Built directly via Streamlit mutable session memories. The application tracks a sliding sequence of the immediate dialogue matrix. This maintains conversation continuity without overloading the context window or causing token bloating.

Long-Term Horizon: Solves the challenge of session state destruction upon page refresh. When a conversation turn concludes, a fast background distillation routine runs. It analyzes the chat interaction, compresses the primary concept into a brief 2-word topic node, and serializes it directly into an asynchronous data ledger (long_term_memory.json).

3. Chronological Mindmap Telemetry (The Visual Tracker)
The Component: Dynamic JavaScript network orchestration via PyVis.

The Execution: The dashboard monitors the long_term_memory.json ledger. If the file is initialized as empty, a fail-safe layout hook prevents interface crashes by rendering a clean baseline initialization tracking node.

The Mechanics: As new science parameters are unlocked in the chat conversation, the backend compiles a live, network node map. It scales the user's research tier status dynamically from a "Cosmic Observer" up to a "Theoretical Researcher" based on the volume of unique long-term nodes retained.

4. Spatio-Temporal Constraint Programming
The Problem: Standard pre-trained foundation models lack a historical or localized anchor point, often leading to immersion-breaking statements regarding modern timelines.

The Solution: The orchestration matrix injects an explicit temporal constraint anchor right into the prompt boundary layer. It locks Neil’s cognitive framework into a relative operational baseline context valid up to the year 2026. This forces the twin to interpret modern technological shifts or space observation milestones through his exact personality construct without breaking character.

🚀 Reproduction & Deployment Guide
1. Environment Setup
Clone this repository to your local directory and install the explicit python packaging matrix:

Bash
pip install streamlit chromadb google-genai pyvis sentence-transformers
2. Run Database Ingestion
Place your raw source text files into the data/ directory and execute the local ingestion processing script to construct your database blocks:

Bash
python ingest.py
3. Execute the UI Hub
To prevent accidental credential leaks, this application uses environment variables for API authentication. Set your Gemini API key in your terminal, then launch the dashboard:

For Windows (PowerShell):

Bash3. Execute the UI Hub
To prevent accidental credential leaks, this application uses environment variables for API authentication. Set your Gemini API key in your terminal, then launch the dashboard:

For Windows (PowerShell):

Bash
$env:GEMINI_API_KEY="API KEY"
streamlit run app.py
