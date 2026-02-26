#!/usr/bin/env python3
"""
Test script for Wikimapia Proxy
"""

import requests
import sys
import time

def test_proxy():
    base_url = "http://localhost:8115"
    
    print("Testing Wikimapia Proxy...")
    
    # Test root endpoint
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✓ Root endpoint accessible")
        else:
            print(f"✗ Root endpoint failed with status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Root endpoint failed: {e}")
        return
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✓ Health endpoint accessible")
        else:
            print(f"✗ Health endpoint failed with status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Health endpoint failed: {e}")
    
    # Test tile endpoint (sample tile)
    try:
        response = requests.get(f"{base_url}/tiles/10/512/512.png")
        if response.status_code == 200 and response.headers['content-type'] == 'image/png':
            print("✓ Tile endpoint working")
        else:
            print(f"✗ Tile endpoint failed with status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Tile endpoint failed: {e}")
    
    print("Test completed.")

if __name__ == "__main__":
    test_proxy()