#!/usr/bin/env python3
"""Test the fixed conversation system"""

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
print("TESTING FIXED CONVERSATION SYSTEM")
print("=" * 60)

# Create the luxury agent
victoria = create_luxury_agent()
print(f"✅ Created agent: {victoria.name}")

# Create a simple test client
client = TinyPerson(name="Test Client")
client.define("occupation", "Tech Entrepreneur")
client.define("interests", ["modern architecture", "smart homes", "privacy"])
client.define("personality", "Direct and analytical")
print(f"✅ Created client: {client.name}")

# Get properties
properties = create_luxury_properties()
print(f"✅ Loaded {len(properties)} properties")

# Create conversation system
conversation_system = PropertyConversation(victoria, properties)

# Run a 2-turn conversation
print("\n" + "=" * 60)
print("RUNNING CONVERSATION (2 turns)")
print("=" * 60)

result = conversation_system.run_conversation(client, num_turns=2)

print("\n" + "=" * 60)
print("CONVERSATION RESULTS")
print("=" * 60)

print(f"\n📊 Conversation Summary:")
print(f"Client: {result['client']}")
print(f"Total exchanges: {len(result['conversation'])}")

if result['conversation']:
    print("\n📝 Conversation History:")
    for speaker, text in result['conversation']:
        preview = text[:150] + "..." if len(text) > 150 else text
        print(f"\n{speaker}: {preview}")
else:
    print("\n⚠️  No conversation recorded!")

analysis = result.get('analysis', {})
print(f"\n📈 Analysis:")
print(f"Interest Level: {analysis.get('interest_level', 'N/A')}/10")
print(f"Engaged: {analysis.get('engaged', False)}")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)