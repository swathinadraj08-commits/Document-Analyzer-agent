"""
Comprehensive test of Document Summarizer Agent
Tests: Upload, Summaries, Insights, Q&A
"""

import requests
import time
import json

BASE_URL = "http://localhost:5000/api"
TEST_DOCUMENT = """
ARTIFICIAL INTELLIGENCE IN 2025

1. OVERVIEW
Artificial Intelligence has transformed industries worldwide. From healthcare diagnostics 
to financial analysis, AI applications continue to grow exponentially. Machine learning 
models now achieve superhuman performance on specialized tasks.

2. KEY BREAKTHROUGHS
Machine vision systems can now identify diseases from medical imaging with 99% accuracy.
Natural language models can understand context and nuance like never before.
Autonomous systems operate in complex environments without human intervention.

3. APPLICATIONS
Healthcare: AI diagnoses diseases earlier and more accurately
Finance: Fraud detection systems prevent billions in losses
Manufacturing: Predictive maintenance reduces downtime
Education: Personalized learning paths for students
Transportation: Self-driving vehicles becoming practical

4. CHALLENGES
Data privacy concerns remain significant. Companies must balance innovation with protection.
Algorithmic bias can perpetuate discrimination if not carefully managed.
Energy consumption of training large models is environmentally concerning.
Job displacement in certain sectors requires societal planning.

5. FUTURE OUTLOOK
By 2030, AI will be integrated into most business processes. Regulations will likely 
increase. The focus will shift to interpretability and safety. Quantum computing may 
unlock new AI capabilities.

6. RECOMMENDATIONS
- Invest in AI safety research
- Develop robust ethical frameworks
- Train workforce for AI-augmented roles
- Balance innovation with regulation
- Ensure equitable access to AI benefits

CONCLUSION
AI in 2025 represents maturity and mainstream adoption, with both tremendous opportunity 
and significant responsibility for developers and organizations.
"""

def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*80}")
    print(f"  {title}")
    print(f"{'='*80}\n")

def test_server_health():
    """Test if server is running"""
    print_section("TEST 1: SERVER HEALTH CHECK")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"✅ Server Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Server Error: {str(e)}")
        return False

def test_file_upload():
    """Test file upload"""
    print_section("TEST 2: FILE UPLOAD")
    try:
        # Create in-memory file using BytesIO to avoid file locking on Windows
        import io
        file_content = io.BytesIO(TEST_DOCUMENT.encode())
        files = {'file': ('test.txt', file_content)}
        
        response = requests.post(
            f"{BASE_URL}/upload",
            files=files,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            session_id = result.get('data', {}).get('session_id')
            print(f"✅ Upload Success: {response.status_code}")
            print(f"   Session ID: {session_id}")
            print(f"   File Name: {result.get('data', {}).get('file_name')}")
            print(f"   Text Length: {result.get('data', {}).get('text_length')} chars")
            print(f"   Message: {result.get('message')}")
            return session_id
        else:
            print(f"❌ Upload Failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Upload Error: {str(e)}")
        return None

def test_summary(session_id, level):
    """Test summary generation"""
    print_section(f"TEST: {level.upper()} LEVEL SUMMARY")
    try:
        response = requests.get(
            f"{BASE_URL}/summarize/{session_id}/{level}",
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            summary = result.get('data', {}).get('summaries', {}).get(level, 'N/A')
            print(f"✅ {level.upper()} Summary Success: {response.status_code}")
            print(f"   Length: {len(summary)} characters")
            print(f"   Content: {summary[:200]}...")
            return True
        else:
            print(f"❌ {level.upper()} Summary Failed: {response.status_code}")
            print(f"   Response: {response.text[:500]}")
            return False
    except Exception as e:
        print(f"❌ {level.upper()} Summary Error: {str(e)}")
        return False

def test_insights(session_id):
    """Test insights extraction"""
    print_section("TEST: INSIGHTS EXTRACTION")
    try:
        response = requests.get(
            f"{BASE_URL}/insights/{session_id}",
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            insights = result.get('data', {}).get('insights', 'N/A')
            print(f"✅ Insights Success: {response.status_code}")
            print(f"   Content: {str(insights)[:300]}...")
            return True
        else:
            print(f"❌ Insights Failed: {response.status_code}")
            print(f"   Response: {response.text[:500]}")
            return False
    except Exception as e:
        print(f"❌ Insights Error: {str(e)}")
        return False

def test_qa(session_id, question):
    """Test Q&A"""
    print_section(f"TEST: Q&A - Question: '{question}'")
    try:
        response = requests.post(
            f"{BASE_URL}/ask/{session_id}",
            json={"question": question},
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json()
            answer = result.get('data', {}).get('answer', 'N/A')
            print(f"✅ Q&A Success: {response.status_code}")
            print(f"   Answer: {answer[:300]}...")
            return True
        else:
            print(f"❌ Q&A Failed: {response.status_code}")
            print(f"   Response: {response.text[:500]}")
            return False
    except Exception as e:
        print(f"❌ Q&A Error: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("  COMPREHENSIVE APPLICATION TEST")
    print("="*80)
    print(f"  Base URL: {BASE_URL}")
    print(f"  Test Document: {len(TEST_DOCUMENT)} characters")
    print("="*80)
    
    results = {}
    
    # Test 1: Server Health
    if not test_server_health():
        print("\n❌ Server is not running! Start it with: python app.py")
        return
    
    # Test 2: Upload File
    session_id = test_file_upload()
    if not session_id:
        print("\n❌ File upload failed!")
        return
    
    # Wait before next request (free tier rate limiting)
    print("\n⏳ Waiting 65 seconds before next request (free tier rate limiting)...")
    time.sleep(65)
    
    # Test 3: Low Summary
    results['low_summary'] = test_summary(session_id, 'low')
    
    # Wait before next request
    print("\n⏳ Waiting 65 seconds before next request...")
    time.sleep(65)
    
    # Test 4: Medium Summary
    results['medium_summary'] = test_summary(session_id, 'medium')
    
    # Wait before next request
    print("\n⏳ Waiting 65 seconds before next request...")
    time.sleep(65)
    
    # Test 5: High Summary
    results['high_summary'] = test_summary(session_id, 'high')
    
    # Wait before next request
    print("\n⏳ Waiting 65 seconds before next request...")
    time.sleep(65)
    
    # Test 6: Insights
    results['insights'] = test_insights(session_id)
    
    # Wait before next request
    print("\n⏳ Waiting 65 seconds before next request...")
    time.sleep(65)
    
    # Test 7: Q&A - Question 1
    results['qa_1'] = test_qa(session_id, "What are the main applications of AI mentioned in the document?")
    
    # Wait before next request
    print("\n⏳ Waiting 65 seconds before next request...")
    time.sleep(65)
    
    # Test 8: Q&A - Question 2
    results['qa_2'] = test_qa(session_id, "What challenges does AI present according to the document?")
    
    # Wait before next request
    print("\n⏳ Waiting 65 seconds before next request...")
    time.sleep(65)
    
    # Test 9: Q&A - Question 3
    results['qa_3'] = test_qa(session_id, "What recommendations are provided for the future of AI?")
    
    # Print Summary
    print_section("FINAL RESULTS SUMMARY")
    print("Test Results:")
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {test_name}: {status}")
    
    passed = sum(1 for r in results.values() if r)
    total = len(results)
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed - check errors above")

if __name__ == "__main__":
    main()
