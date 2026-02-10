import streamlit as st
import requests

st.set_page_config(page_title="ResearchForge", layout="wide")

st.title("🧪 ResearchForge: Autonomous Capstone Agent")
st.markdown("Enter a project specification. Specialized agents will execute the **ReAct + ToT** protocol.")


with st.sidebar:
    st.header("Settings")
    st.info("API Keys are loaded from .env file in the root directory.")

task = st.text_input("Enter Research Topic:", placeholder="e.g., The Future of Quantum Computing")

if st.button("Start ResearchForge Protocol"):
    if not task:
        st.warning("Please enter a research specification.")
    else:
        with st.status("🚀 ResearchForge active... (This may take a minute)", expanded=True) as status:
            st.write("Initializing 6-Step Protocol...")
            
            try:
                response = requests.post("http://localhost:8000/research", json={"task": task})
                if response.status_code == 200:
                    result = response.json()
                    status.update(label="✅ Capstone Project Generated!", state="complete", expanded=False)
                    
                    st.divider()
                    
                    # Dashboard Layout
                    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📄 Final Paper", "🏗️ Architecture", "🔬 Scoping & Lit", "💻 Prototype", "📊 Evaluation"])
                    
                    with tab1:
                        st.subheader("IEEE-Format Paper")
                        st.markdown(result.get('final_paper', "No paper generated."))
                        
                    with tab2:
                        st.subheader("System Architecture")
                        st.markdown(result.get('architecture_design', "No design generated."))
                        
                    with tab3:
                        st.subheader("Project Scoping")
                        st.json(result.get('project_scope', {}))
                        st.subheader("Literature Review")
                        for paper in result.get('literature_review', []):
                            st.info(paper)
                            
                    with tab4:
                        st.subheader("Implementation Strategy")
                        for snippet in result.get('prototype_code', []):
                            st.markdown(snippet)
                            
                    with tab5:
                        st.subheader("Evaluation Metrics")
                        st.json(result.get('evaluation_metrics', {}))
                        
                    with st.expander("🔍 Full Agent State (Debug)"):
                        st.json(result)
                        
                else:
                     status.update(label="❌ Error", state="error")
                     st.error(f"Backend returned error: {response.status_code}")
                     st.text(response.text)
            except Exception as e:
                status.update(label="❌ Connection Error", state="error")
                st.error(f"Failed to connect to backend: {e}")

