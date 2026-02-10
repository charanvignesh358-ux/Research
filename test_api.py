"""
🧪 API TESTING SCRIPT
Tests all endpoints and functionality of the Autonomous Research Agent

Usage:
    python test_api.py
"""

import asyncio
import json
import time
import requests
import websockets
from typing import Dict, Any

# Configuration
API_BASE_URL = "http://localhost:8000"
WS_URL = "ws://localhost:8000/ws/research"

# ANSI color codes
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"


def print_success(message: str):
    print(f"{GREEN}✓ {message}{RESET}")


def print_error(message: str):
    print(f"{RED}✗ {message}{RESET}")


def print_warning(message: str):
    print(f"{YELLOW}⚠ {message}{RESET}")


def print_info(message: str):
    print(f"{BLUE}ℹ {message}{RESET}")


def print_header(title: str):
    print(f"\n{'='*60}")
    print(f"{BLUE}{title:^60}{RESET}")
    print(f"{'='*60}\n")


# ============================================================
# TEST 1: Health Check
# ============================================================
def test_health_check():
    print_header("TEST 1: Health Check")
    
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print_success("API is healthy")
            print_info(f"Status: {data.get('status')}")
            print_info(f"Agents: {', '.join(data.get('agents', []))}")
            print_info(f"Features: {', '.join(data.get('features', []))}")
            return True
        else:
            print_error(f"Health check failed with status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to API. Is the backend running?")
        return False
    except Exception as e:
        print_error(f"Health check failed: {str(e)}")
        return False


# ============================================================
# TEST 2: REST API Research Endpoint
# ============================================================
def test_rest_api():
    print_header("TEST 2: REST API Research Endpoint")
    
    try:
        print_info("Sending research request...")
        print_info("Topic: 'Quantum Computing Applications'")
        
        payload = {
            "task": "Quantum Computing Applications",
            "depth": "standard"
        }
        
        start_time = time.time()
        response = requests.post(
            f"{API_BASE_URL}/research",
            json=payload,
            timeout=180  # 3 minutes timeout
        )
        duration = time.time() - start_time
        
        if response.status_code == 200:
            data = response.json()
            print_success(f"Research completed in {duration:.2f} seconds")
            
            # Validate response structure
            required_fields = [
                'project_scope', 'literature_review', 'retrieved_chunks',
                'architecture_design', 'statistics', 'images',
                'evaluation_metrics', 'final_paper', 'logs'
            ]
            
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print_warning(f"Missing fields: {', '.join(missing_fields)}")
            else:
                print_success("All required fields present")
            
            # Check Top-K chunks
            chunks = data.get('retrieved_chunks', [])
            if len(chunks) >= 3:
                print_success(f"Retrieved {len(chunks)} chunks (Top-K working)")
                for i, chunk in enumerate(chunks[:3]):
                    print_info(f"  Chunk {i+1}: Score {chunk.get('score', 0):.2f} - {chunk.get('source', 'Unknown')}")
            else:
                print_warning(f"Only {len(chunks)} chunks retrieved (expected 3+)")
            
            # Check credibility score
            eval_metrics = data.get('evaluation_metrics', {})
            credibility = eval_metrics.get('overall_credibility_score', 0)
            if credibility > 0:
                print_success(f"Credibility score: {credibility}%")
            else:
                print_warning("No credibility score available")
            
            # Check report length
            report = data.get('final_paper', '')
            if len(report) > 500:
                print_success(f"Report generated: {len(report)} characters")
            else:
                print_warning(f"Report seems short: {len(report)} characters")
            
            return True
            
        else:
            print_error(f"Research failed with status {response.status_code}")
            print_error(response.text)
            return False
            
    except requests.exceptions.Timeout:
        print_error("Request timed out (>3 minutes)")
        return False
    except Exception as e:
        print_error(f"REST API test failed: {str(e)}")
        return False


# ============================================================
# TEST 3: WebSocket Streaming
# ============================================================
async def test_websocket():
    print_header("TEST 3: WebSocket Streaming")
    
    try:
        print_info(f"Connecting to {WS_URL}...")
        
        async with websockets.connect(WS_URL, ping_timeout=None) as websocket:
            print_success("WebSocket connected")
            
            # Send research task
            task = {"task": "Artificial Intelligence in Healthcare"}
            await websocket.send(json.dumps(task))
            print_info("Research task sent")
            
            phase_updates = 0
            complete_received = False
            
            # Receive updates
            print_info("Receiving updates...")
            try:
                async for message in websocket:
                    data = json.loads(message)
                    msg_type = data.get('type')
                    
                    if msg_type == 'status':
                        print_info(f"Status: {data.get('message')}")
                    
                    elif msg_type == 'phase_update':
                        phase_updates += 1
                        phase = data.get('phase')
                        node = data.get('node')
                        print_success(f"Phase update #{phase_updates}: {phase} ({node})")
                        
                        # Show logs
                        logs = data.get('logs', [])
                        if logs:
                            for log in logs[-2:]:  # Show last 2 logs
                                print(f"    {log}")
                    
                    elif msg_type == 'complete':
                        complete_received = True
                        print_success(f"Research completed! ({phase_updates} phase updates)")
                        break
                    
                    elif msg_type == 'error':
                        print_error(f"Error: {data.get('message')}")
                        return False
                    
            except asyncio.TimeoutError:
                print_warning("WebSocket timed out")
            
            if complete_received and phase_updates >= 5:
                print_success("WebSocket streaming working correctly")
                return True
            else:
                print_warning(f"Only received {phase_updates} updates (expected 6+)")
                return False
                
    except Exception as e:
        print_error(f"WebSocket test failed: {str(e)}")
        return False


# ============================================================
# TEST 4: RAG System
# ============================================================
def test_rag_system():
    print_header("TEST 4: RAG System")
    
    try:
        from backend.app.services.rag_service import RAGService
        
        # Test 1: Add documents
        print_info("Adding test documents to vector database...")
        test_docs = [
            "Quantum computing uses quantum bits or qubits for computation.",
            "Machine learning is a subset of artificial intelligence.",
            "Blockchain technology enables decentralized transactions.",
            "Neural networks are inspired by biological neural systems."
        ]
        
        num_added = RAGService.add_documents(test_docs, source="test_source.pdf")
        print_success(f"Added {num_added} documents")
        
        # Test 2: Query retrieval
        print_info("Testing semantic search...")
        results = RAGService.query("quantum computing", n_results=3)
        
        if len(results) > 0:
            print_success(f"Retrieved {len(results)} chunks")
            for i, result in enumerate(results):
                print_info(f"  Chunk {i+1}:")
                print(f"    Text: {result['text'][:60]}...")
                print(f"    Source: {result['source']}")
                print(f"    Score: {result['score']:.2f}")
            
            # Verify relevance
            if results[0]['text'].lower().find('quantum') != -1:
                print_success("Top result is relevant to query")
            else:
                print_warning("Top result may not be relevant")
            
            return True
        else:
            print_error("No results returned from RAG system")
            return False
            
    except ImportError:
        print_error("Cannot import RAG service. Is backend running?")
        return False
    except Exception as e:
        print_error(f"RAG test failed: {str(e)}")
        return False


# ============================================================
# TEST 5: Agent Pipeline
# ============================================================
async def test_agent_pipeline():
    print_header("TEST 5: Agent Pipeline")
    
    try:
        from backend.app.graph import graph
        from backend.app.model import AgentState
        
        print_info("Initializing state...")
        initial_state = {
            "task": "Impact of AI on Education",
            "logs": [],
            "current_phase": "Planning",
            "project_scope": {},
            "literature_review": [],
            "retrieved_chunks": [],
            "architecture_design": "",
            "statistics": [],
            "images": [],
            "evaluation_metrics": {},
            "final_paper": "",
            "messages": []
        }
        
        print_info("Executing agent pipeline...")
        start_time = time.time()
        
        result = await graph.ainvoke(initial_state)
        
        duration = time.time() - start_time
        print_success(f"Pipeline completed in {duration:.2f} seconds")
        
        # Verify each agent ran
        agents_run = {
            'Planner': bool(result.get('project_scope')),
            'Searcher': bool(result.get('literature_review')),
            'Reader': bool(result.get('retrieved_chunks')),
            'Analyst': bool(result.get('architecture_design')),
            'Fact Checker': bool(result.get('evaluation_metrics')),
            'Reporter': bool(result.get('final_paper'))
        }
        
        for agent, ran in agents_run.items():
            if ran:
                print_success(f"{agent} agent executed")
            else:
                print_error(f"{agent} agent did not execute")
        
        # Check logs
        logs = result.get('logs', [])
        print_info(f"Generated {len(logs)} log entries")
        
        return all(agents_run.values())
        
    except ImportError:
        print_error("Cannot import agent pipeline. Check backend structure.")
        return False
    except Exception as e:
        print_error(f"Agent pipeline test failed: {str(e)}")
        return False


# ============================================================
# MAIN TEST RUNNER
# ============================================================
async def run_all_tests():
    print_header("AUTONOMOUS RESEARCH AGENT - API TESTING")
    print_info("Starting comprehensive API tests...\n")
    
    results = {
        "Health Check": False,
        "REST API": False,
        "WebSocket": False,
        "RAG System": False,
        "Agent Pipeline": False
    }
    
    # Test 1: Health Check
    results["Health Check"] = test_health_check()
    
    if not results["Health Check"]:
        print_error("\nBackend not running. Please start the backend first.")
        print_info("Run: uvicorn backend.app.main:app --reload")
        return
    
    # Test 2: REST API (Optional - takes 2-3 minutes)
    print_info("\nREST API test takes 2-3 minutes. Run it? (y/n): ", end='')
    if input().lower().strip() == 'y':
        results["REST API"] = test_rest_api()
    else:
        print_warning("Skipping REST API test")
    
    # Test 3: WebSocket
    print_info("\nWebSocket test takes 2-3 minutes. Run it? (y/n): ", end='')
    if input().lower().strip() == 'y':
        results["WebSocket"] = await test_websocket()
    else:
        print_warning("Skipping WebSocket test")
    
    # Test 4: RAG System
    results["RAG System"] = test_rag_system()
    
    # Test 5: Agent Pipeline
    print_info("\nAgent pipeline test takes 2-3 minutes. Run it? (y/n): ", end='')
    if input().lower().strip() == 'y':
        results["Agent Pipeline"] = await test_agent_pipeline()
    else:
        print_warning("Skipping Agent Pipeline test")
    
    # Final Summary
    print_header("TEST RESULTS SUMMARY")
    
    for test_name, passed in results.items():
        if passed:
            print_success(f"{test_name}: PASSED")
        elif passed is False:
            print_error(f"{test_name}: FAILED")
        else:
            print_warning(f"{test_name}: SKIPPED")
    
    passed_tests = sum(1 for v in results.values() if v is True)
    total_tests = sum(1 for v in results.values() if v is not None)
    
    print(f"\n{BLUE}Total: {passed_tests}/{total_tests} tests passed{RESET}")
    
    if passed_tests == total_tests:
        print_success("\nAll tests passed! System is working correctly.")
    else:
        print_warning("\nSome tests failed. Check error messages above.")


if __name__ == "__main__":
    try:
        asyncio.run(run_all_tests())
    except KeyboardInterrupt:
        print_warning("\n\nTests interrupted by user")
    except Exception as e:
        print_error(f"\nTest suite failed: {str(e)}")
