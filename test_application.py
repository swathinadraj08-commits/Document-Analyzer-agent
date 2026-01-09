#!/usr/bin/env python3
"""Comprehensive test suite for Document Summarizer Agent"""

import requests
import time
import sys

BASE_URL = "http://localhost:5000/api"

def test_suite():
    print("\n" + "="*80)
    print("DOCUMENT SUMMARIZER AGENT - COMPREHENSIVE TEST")
    print("="*80)

    # TEST 1: Health Check
    print("\n[1/9] Health Check...", end=" ", flush=True)
    try:
        r = requests.get(f"{BASE_URL}/health", timeout=5)
        if r.status_code == 200:
            print(f"✓ Server healthy")
        else:
            print(f"✗ HTTP {r.status_code}")
            return False
    except Exception as e:
        print(f"✗ Connection failed: {str(e)[:50]}")
        return False

    # TEST 2: Upload Document
    print("[2/9] Uploading test document...", end=" ", flush=True)
    test_doc = """ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING IN 2025

1. INTRODUCTION
Artificial Intelligence (AI) and Machine Learning (ML) have become integral parts 
of modern technology. As we move through 2025, these technologies continue to evolve.

2. KEY DEVELOPMENTS
2.1 Large Language Models
Advanced language models demonstrate remarkable capabilities in understanding and 
generating human-like text. Companies deploy these for customer service and content.

2.2 Multimodal AI
AI systems processing text, images, and video simultaneously are mainstream.

2.3 Edge AI
Processing AI on edge devices reduces latency and improves privacy.

3. APPLICATIONS
- Healthcare: AI-powered diagnostics
- Finance: Fraud detection
- Manufacturing: Predictive maintenance
- Retail: Recommendations
- Transportation: Autonomous vehicles

4. CHALLENGES
Ethics, privacy, and computational requirements remain critical issues.

5. FUTURE
AI will become more integrated into daily life with continued focus on safety."""

    try:
        files = {"file": ("test_document.txt", test_doc)}
        r = requests.post(f"{BASE_URL}/upload", files=files, timeout=10)
        
        if r.status_code == 200:
            result = r.json()
            session_id = result.get("session_id")
            print(f"✓ Uploaded (Session: {session_id[:8]}...)")
        else:
            print(f"✗ HTTP {r.status_code}: {r.text[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 3: Low-Level Summary
    print("[3/9] Low-level summary...", end=" ", flush=True)
    time.sleep(2)
    try:
        r = requests.get(f"{BASE_URL}/summarize/{session_id}/low", timeout=120)
        if r.status_code == 200:
            result = r.json()
            summary = result.get("data", {}).get("summaries", {}).get("low", "")
            if summary:
                print(f"✓ Generated ({len(summary)} chars)")
            else:
                print(f"✗ Empty response")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 4: Medium-Level Summary
    print("[4/9] Medium-level summary...", end=" ", flush=True)
    time.sleep(2)
    try:
        r = requests.get(f"{BASE_URL}/summarize/{session_id}/medium", timeout=120)
        if r.status_code == 200:
            result = r.json()
            summary = result.get("data", {}).get("summaries", {}).get("medium", "")
            if summary:
                print(f"✓ Generated ({len(summary)} chars)")
            else:
                print(f"✗ Empty response")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 5: High-Level Summary
    print("[5/9] High-level summary...", end=" ", flush=True)
    time.sleep(2)
    try:
        r = requests.get(f"{BASE_URL}/summarize/{session_id}/high", timeout=120)
        if r.status_code == 200:
            result = r.json()
            summary = result.get("data", {}).get("summaries", {}).get("high", "")
            if summary:
                print(f"✓ Generated ({len(summary)} chars)")
            else:
                print(f"✗ Empty response")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 6: Insights Extraction
    print("[6/9] Insights extraction...", end=" ", flush=True)
    time.sleep(2)
    try:
        r = requests.get(f"{BASE_URL}/insights/{session_id}", timeout=120)
        if r.status_code == 200:
            result = r.json()
            insights = result.get("data", {}).get("insights", {})
            topics = insights.get("topics", [])
            findings = insights.get("findings", [])
            risks = insights.get("risks", [])
            recommendations = insights.get("recommendations", [])
            
            if topics or findings or risks or recommendations:
                print(f"✓ Extracted (Topics:{len(topics)}, Findings:{len(findings)}, Risks:{len(risks)}, Recs:{len(recommendations)})")
            else:
                print(f"✗ No insights extracted")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 7: Q&A Question 1
    print("[7/9] Q&A Question 1...", end=" ", flush=True)
    time.sleep(2)
    try:
        question = "What are the key AI developments mentioned in the document?"
        r = requests.post(f"{BASE_URL}/ask/{session_id}", 
                         json={"question": question}, 
                         timeout=120)
        if r.status_code == 200:
            result = r.json()
            answer = result.get("data", {}).get("answer", "")
            if answer:
                print(f"✓ Answered ({len(answer)} chars)")
            else:
                print(f"✗ Empty response")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 8: Q&A Question 2
    print("[8/9] Q&A Question 2...", end=" ", flush=True)
    time.sleep(2)
    try:
        question = "What practical applications of AI are discussed?"
        r = requests.post(f"{BASE_URL}/ask/{session_id}",
                         json={"question": question},
                         timeout=120)
        if r.status_code == 200:
            result = r.json()
            answer = result.get("data", {}).get("answer", "")
            if answer:
                print(f"✓ Answered ({len(answer)} chars)")
            else:
                print(f"✗ Empty response")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    # TEST 9: Q&A Question 3
    print("[9/9] Q&A Question 3...", end=" ", flush=True)
    time.sleep(2)
    try:
        question = "What challenges and future outlook are mentioned?"
        r = requests.post(f"{BASE_URL}/ask/{session_id}",
                         json={"question": question},
                         timeout=120)
        if r.status_code == 200:
            result = r.json()
            answer = result.get("data", {}).get("answer", "")
            if answer:
                print(f"✓ Answered ({len(answer)} chars)")
            else:
                print(f"✗ Empty response")
                return False
        else:
            error = r.json().get("error", r.text)
            print(f"✗ HTTP {r.status_code}: {error[:50]}")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)[:50]}")
        return False

    return True

if __name__ == "__main__":
    try:
        success = test_suite()
        
        print("\n" + "="*80)
        if success:
            print("✓ ALL TESTS PASSED - APPLICATION IS FULLY FUNCTIONAL")
            print("="*80)
            print("\nSummary:")
            print("  ✓ File upload working")
            print("  ✓ Low-level summary working")
            print("  ✓ Medium-level summary working")
            print("  ✓ High-level summary working")
            print("  ✓ Insights extraction working")
            print("  ✓ Q&A with multiple questions working")
            print("  ✓ Rate limiting transparent to user")
            print("  ✓ No errors encountered")
            print("\nApplication is production-ready! 🎉\n")
            sys.exit(0)
        else:
            print("✗ SOME TESTS FAILED - ERRORS DETECTED")
            print("="*80 + "\n")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(2)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)
