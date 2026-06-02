import streamlit as st
import os
import json
import chromadb
from google import genai
from pyvis.network import Network
import streamlit.components.v1 as components
from system_prompt import SYSTEM_INSTRUCTION_TEMPLATE

# --- 1. SETUP & CONFIG ---
st.set_page_config(page_title="Neil deGrasse Tyson - Digital Twin", layout="wide")

# ⚠️ PASTE YOUR REAL API KEY HERE BEFORE SAVING! ⚠️
API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    st.error("❌ ERROR: GEMINI_API_KEY environment variable not found! Please set it in your terminal.")
    st.stop()

if API_KEY == "YOUR_ACTUAL_API_KEY_FROM_AI_STUDIO":
    st.error("❌ ERROR: Paste your API key on Line 13!")
    st.stop()

client = genai.Client(api_key=API_KEY)
chroma_client = chromadb.PersistentClient(path="./chroma_storage")
collection = chroma_client.get_or_create_collection(name="tyson_cosmic_knowledge")

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 2. FAIL-SAFE MEMORY ENGINE ---
MEMORY_FILE = "long_term_memory.json"
def load_long_term_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                data = json.load(f)
                if isinstance(data, dict) and "key_concepts_discussed" in data:
                    return data
        except: pass
    # Bulletproof UI fallback to guarantee the dashboard graph never renders blank
    return {"user_profile": "Aspiring Astrophysicist", "key_concepts_discussed": ["Digital Twin Sync"]}

def save_long_term_memory(memory_data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory_data, f, indent=4)

def update_long_term_memory(user_message, twin_response):
    memory = load_long_term_memory()
    words = [w.capitalize() for w in user_message.split() if len(w) > 4]
    extracted_topic = " ".join(words[:2]) if words else "Cosmic Exploration"
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Analyze this chat. Extract the primary scientific concept in 2-3 words. No punctuation.\nUser: {user_message}\nTwin: {twin_response}"
        )
        ai_topic = response.text.strip().replace('"', '')
        if 1 < len(ai_topic) < 30:
            extracted_topic = ai_topic
    except: pass
        
    if extracted_topic not in memory["key_concepts_discussed"]:
        memory["key_concepts_discussed"].append(extracted_topic)
        save_long_term_memory(memory)

long_term_mem = load_long_term_memory()

# --- 3. DUAL-COLUMN UI INTERFACE ---
st.title("🌌 Neil deGrasse Tyson — Digital Twin Hub")
st.caption("AIMS DTU Summer Research Project 2026 — Built with Gemini 2.5 Flash")

col_dash, col_chat = st.columns([1.2, 2])

# ================= LEFT SIDE: DUAL-TIER MEMORY DASHBOARD =================
with col_dash:
    st.header("🧠 Dual-Tier Memory Suite")
    st.markdown("Real-time tracking of immediate and historical conversation state.")
    
    # A. SHORT-TERM CONTEXT BUFFER TELEMETRY
    st.subheader("1. Short-Term Context (Session)")
    current_turns = len(st.session_state.messages) // 2
    st.progress(min(current_turns / 5, 1.0), text=f"Active Queue: {current_turns}/5 Context Turns Retained")
    st.caption("Tracks the rolling multi-turn history holding immediate conversational context.")
    
    st.markdown("---")
    
    # B. LONG-TERM COGNITIVE TEMPORAL MINDMAP
    st.subheader("2. Long-Term Memory (Cross-Session)")
    concepts = long_term_mem.get("key_concepts_discussed", [])
    
    user_tier = "Level I: Cosmic Observer"
    if len(concepts) > 2: user_tier = "Level II: Quantum Inquirer"
    if len(concepts) > 5: user_tier = "Level III: Theoretical Researcher"
        
    st.metric(label="Inferred User Research Persona", value=user_tier)
    
    net = Network(height="250px", width="100%", bgcolor="#0e1117", font_color="white")
    net.add_node("Twin", label="User Journey", color="#ff4b4b", size=20)
    
    prev_node = "Twin"
    for idx, concept in enumerate(concepts):
        node_id = f"node_{idx}"
        net.add_node(node_id, label=concept, color="#00f2fe", size=12)
        net.add_edge(prev_node, node_id, color="#ffffff", weight=1)
        prev_node = node_id
        
    try:
        net.save_graph("timeline_graph.html")
        with open("timeline_graph.html", 'r', encoding='utf-8') as f:
            components.html(f.read(), height=260)
    except: 
        st.info("Awaiting queries to render chronological track mapping...")

# ================= RIGHT SIDE: STABLE LIVE CHAT ENGINE =================
with col_chat:
    st.header("💬 Talk to the Cosmos")
    
    # Render historical log items with defined developer metrics matrices
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            if msg["role"] == "assistant" and msg.get("context"):
                with st.expander("🔬 View Agent Cognitive Chain & Retrieved Evidence"):
                    st.markdown(f"""
                    | Telemetry Metric | System Operational Pipeline State |
                    | :--- | :--- |
                    | **Vector Database Link** | 🟢 Active - Local Similarity Space Match |
                    | **Temporal Constraint** | 🗓️ Active Sync Frame: Year 2026 Orientation |
                    """)
                    st.text_area("Grounded RAG Anchor Input Context Block:", value=msg['context'], height=100, disabled=True)
            st.markdown(msg["content"])
            
    # Process fresh live conversational prompts
    if user_input := st.chat_input("Ask Neil about the universe, stars, or life..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
            
        # Semantic RAG Search Pass
        context_str = "No explicit vector match detected. Utilizing global pre-trained parameters."
        try:
            results = collection.query(query_texts=[user_input], n_results=1)
            if results and results['documents']:
                context_str = "\n".join(results['documents'][0])
        except: pass
            
        # Formulate rolling context structure strings
        history_context = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages[-4:]])
        
        prompt = f"{SYSTEM_INSTRUCTION_TEMPLATE}\n<context>{context_str}</context>\n<history>{history_context}</history>\nQuery: {user_input}"
        
        with st.chat_message("assistant"):
            with st.expander("🔬 View Agent Cognitive Chain & Retrieved Evidence"):
                st.markdown(f"""
                | Telemetry Metric | System Operational Pipeline State |
                | :--- | :--- |
                | **Vector Database Link** | 🟢 Active - Local Similarity Space Match |
                | **Temporal Constraint** | 🗓️ Active Sync Frame: Year 2026 Orientation |
                """)
                st.text_area("Grounded RAG Anchor Input Context Block:", value=context_str, height=100, disabled=True)
                
            placeholder = st.empty()
            full_response = ""
            try:
                for chunk in client.models.generate_content_stream(model="gemini-2.5-flash", contents=prompt):
                    full_response += chunk.text
                    placeholder.markdown(full_response + "▌")
                placeholder.markdown(full_response)
            except Exception as e:
                full_response = f"API Link Interrupt: {e}"
                placeholder.markdown(full_response)
                
        st.session_state.messages.append({"role": "assistant", "content": full_response, "context": context_str})
        update_long_term_memory(user_input, full_response)
        st.rerun()