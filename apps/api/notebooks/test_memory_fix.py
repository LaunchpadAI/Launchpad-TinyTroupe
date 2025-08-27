#!/usr/bin/env python3
"""Test the memory error fix for multiple conversations"""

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
print("TESTING MEMORY ERROR FIX")
print("=" * 60)

# Method 1: Reuse same Victoria (might trigger memory issue)
print("\n📋 Method 1: Reusing same Victoria agent")
print("-" * 40)

victoria = create_luxury_agent()
properties = create_luxury_properties()
conversation_system = PropertyConversation(victoria, properties)

# Create 3 test clients
clients = []
for i in range(3):
    client = TinyPerson(name=f"Test Client {i+1}")
    client.define("occupation", f"Professional {i+1}")
    client.define("interests", ["luxury real estate"])
    client.define("personality", "Friendly and engaged")
    clients.append(client)
    print(f"✅ Created {client.name}")

# Run conversations
conversations = []
for i, client in enumerate(clients):
    print(f"\n🎯 Consultation {i+1} with {client.name}")
    try:
        result = conversation_system.run_conversation(client, num_turns=2)
        conversations.append(result)
        print(f"✅ Conversation completed successfully")
    except Exception as e:
        print(f"❌ Error in consultation {i+1}: {e}")
        break

print(f"\n📊 Completed {len(conversations)} out of {len(clients)} consultations")

# Method 2: Create new Victoria for each consultation  
print("\n" + "=" * 60)
print("📋 Method 2: Creating new Victoria for each consultation")
print("-" * 40)

# Create new clients
clients2 = []
for i in range(3):
    client = TinyPerson(name=f"Client {i+1}")
    client.define("occupation", f"Executive {i+1}")
    client.define("interests", ["modern architecture"])
    client.define("personality", "Direct and analytical")
    clients2.append(client)
    print(f"✅ Created {client.name}")

# Run conversations with fresh Victoria each time
conversations2 = []
for i, client in enumerate(clients2):
    print(f"\n🎯 Consultation {i+1} with {client.name}")
    try:
        # Create fresh Victoria for each consultation
        victoria_fresh = create_luxury_agent()
        conversation_system_fresh = PropertyConversation(victoria_fresh, properties)
        
        result = conversation_system_fresh.run_conversation(client, num_turns=2)
        conversations2.append(result)
        print(f"✅ Conversation completed successfully")
    except Exception as e:
        print(f"❌ Error in consultation {i+1}: {e}")
        break

print(f"\n📊 Completed {len(conversations2)} out of {len(clients2)} consultations")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)
print("\n📝 Summary:")
print(f"Method 1 (Reused Victoria): {len(conversations)}/{len(clients)} successful")
print(f"Method 2 (Fresh Victoria): {len(conversations2)}/{len(clients2)} successful")

if len(conversations2) > len(conversations):
    print("\n💡 Recommendation: Create a fresh Victoria agent for each consultation")
else:
    print("\n✅ Error handling appears to be working!")