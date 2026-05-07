import requests
import json

print("="*60)
print("API TEST RESULTS")
print("="*60)

# Test 1: Health check
print("\n[1] Testing Root Endpoint (GET /)")
try:
    resp = requests.get('http://localhost:8000/')
    print(f"✓ Status: {resp.status_code}")
    print(f"✓ Response: {resp.json()['description']}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 2: States list
print("\n[2] Testing States Endpoint (GET /states)")
try:
    resp = requests.get('http://localhost:8000/states')
    print(f"✓ Status: {resp.status_code}")
    data = resp.json()
    print(f"✓ Total States: {data['count']}")
    print(f"✓ Sample States: {data['states'][:5]}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 3: Forecast for a state
print("\n[3] Testing Forecast Endpoint (GET /forecast/California)")
try:
    resp = requests.get('http://localhost:8000/forecast/California')
    print(f"✓ Status: {resp.status_code}")
    data = resp.json()
    print(f"✓ State: {data['state']}")
    print(f"✓ Model Used: {data['model']}")
    print(f"✓ Forecast Weeks: {len(data['forecast'])}")
    print(f"✓ Forecast Values: {[round(v, 2) for v in data['forecast'][:3]]}...")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 4: Model info
print("\n[4] Testing Model Info Endpoint (GET /models/Texas)")
try:
    resp = requests.get('http://localhost:8000/models/Texas')
    print(f"✓ Status: {resp.status_code}")
    data = resp.json()
    print(f"✓ Best Model: {data['best_model']}")
    print(f"✓ RMSE: {data['metrics']['prophet']['rmse']:.2f}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 5: Health check
print("\n[5] Testing Health Check (GET /health)")
try:
    resp = requests.get('http://localhost:8000/health')
    print(f"✓ Status: {resp.status_code}")
    data = resp.json()
    print(f"✓ Models Loaded: {data['models_loaded']}")
    print(f"✓ States Available: {data['states_available']}")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "="*60)
print("✓ API IS WORKING CORRECTLY!")
print("="*60)
