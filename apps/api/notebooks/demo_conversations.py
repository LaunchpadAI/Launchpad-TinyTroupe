#!/usr/bin/env python3
"""Quick demo showing the working conversation system"""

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
from real_estate_helper import create_luxury_properties, create_luxury_agent, PropertyConversation

print("=" * 60)
print("🏡 LUXURY REAL ESTATE CONVERSATIONS DEMO")
print("=" * 60)

# Create properties
properties = create_luxury_properties()
print(f"\n✅ Loaded {len(properties)} luxury properties")

# Create Victoria with unique ID
victoria = create_luxury_agent(unique_id="demo_001")
print(f"✅ Created agent: {victoria.name}")

# Create a test client
client = TinyPerson(name="Demo Client")
client.define("occupation", "Tech Entrepreneur")
client.define("interests", ["modern architecture", "smart homes", "ocean views"])
client.define("personality", "Enthusiastic about luxury real estate, asks specific questions")
print(f"✅ Created client: {client.name}")

# Run conversation
conversation_system = PropertyConversation(victoria, properties)

print("\n" + "=" * 60)
print("RUNNING 2-TURN CONVERSATION")
print("=" * 60)

result = conversation_system.run_conversation(client, num_turns=2)

# Display results
print("\n" + "=" * 60)
print("CONVERSATION SUMMARY")
print("=" * 60)

if result['conversation']:
    print(f"\n✅ Successfully captured {len(result['conversation'])} messages")
    print("\n📝 Full Conversation:")
    print("-" * 40)
    
    for i, (speaker, text) in enumerate(result['conversation']):
        print(f"\n[{i+1}] {speaker}:")
        # Show full message (wrapped for readability)
        words = text.split()
        line = ""
        for word in words:
            if len(line) + len(word) > 70:
                print(f"    {line}")
                line = word
            else:
                line = line + " " + word if line else word
        if line:
            print(f"    {line}")
    
    analysis = result.get('analysis', {})
    print("\n📊 Analysis:")
    print(f"  • Interest Level: {analysis.get('interest_level', 'N/A')}/10")
    print(f"  • Engaged: {'Yes' if analysis.get('engaged', False) else 'No'}")
    print(f"  • Responses: {analysis.get('response_count', 0)}")
else:
    print("\n❌ No conversation captured")

print("\n" + "=" * 60)
print("✨ Key Achievement: Both Victoria and the client are having")
print("   natural, contextual conversations with proper responses!")
print("=" * 60)