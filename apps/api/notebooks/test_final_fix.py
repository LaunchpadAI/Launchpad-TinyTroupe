#!/usr/bin/env python3
"""Test the final fix with memory clearing"""

import sys
import os
from pathlib import Path
import dotenv

# Setup paths
notebook_dir = Path.cwd()
api_dir = notebook_dir.parent
root_dir = api_dir.parent.parent
sys.path.append(str(api_dir))
sys.path.append(str(root_dir / 'packages' / 'tinytroupe-original'))

# Load environment
dotenv.load_dotenv()

# Import TinyTroupe
from tinytroupe.agent import TinyPerson
from real_estate_helper import PropertyConversation, create_luxury_properties, create_luxury_agent

print("=" * 60)
print("TESTING FINAL FIX WITH MEMORY CLEARING")
print("=" * 60)

# Test with memory clearing in run_conversation
print("\n📋 Testing with memory clearing")
print("-" * 40)

victoria = create_luxury_agent()
properties = create_luxury_properties()
conversation_system = PropertyConversation(victoria, properties)

# Create 4 test clients to really test the memory issue
clients = []
for i in range(4):
    client = TinyPerson(name=f"Test Client {i+1}")
    client.define("occupation", f"Professional {i+1}")
    client.define("interests", ["luxury real estate", "modern architecture"])
    client.define("personality", "Engaged and interested")
    clients.append(client)
    print(f"✅ Created {client.name}")

# Run conversations
successful_conversations = 0
for i, client in enumerate(clients):
    print(f"\n🎯 Consultation {i+1} with {client.name}")
    try:
        result = conversation_system.run_conversation(client, num_turns=2)
        successful_conversations += 1
        print(f"✅ Conversation completed successfully")
        
        # Check if we got actual conversation
        if result['conversation']:
            print(f"   - Exchanges captured: {len(result['conversation'])}")
        else:
            print(f"   - Warning: No conversation captured")
    except Exception as e:
        print(f"❌ Error in consultation {i+1}: {str(e)[:100]}")
        break

print(f"\n📊 Results: {successful_conversations}/{len(clients)} consultations successful")

if successful_conversations == len(clients):
    print("✅ SUCCESS: All consultations completed without memory errors!")
else:
    print(f"⚠️  Only {successful_conversations} out of {len(clients)} consultations succeeded")
    print("\nAlternative solution: Use unique Victoria agents for each consultation")
    print("Example: victoria = create_luxury_agent(unique_id=session_id)")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)