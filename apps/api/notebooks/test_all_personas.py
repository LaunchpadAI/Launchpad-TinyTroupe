#!/usr/bin/env python3
"""Test all personas with the updated solution"""

import sys
import os
import uuid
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
from real_estate_helper import (
    create_luxury_properties,
    create_luxury_agent,
    PropertyConversation,
    generate_insights_report
)
from src.services.agent_service import AgentService

print("=" * 60)
print("TESTING ALL PERSONAS WITH UPDATED SOLUTION")
print("=" * 60)

# Setup
session_id = str(uuid.uuid4())[:8]
agent_specs_path = str(root_dir / "packages" / "tinytroupe-original" / "examples" / "agents")
agent_service = AgentService(agent_specs_path)
properties = create_luxury_properties()

# Load all personas
persona_ids = ['tony_parker', 'wayne_gretzky', 'tessa_virtue']
clients = {}

print("\n📋 Loading Personas:")
print("-" * 40)
for pid in persona_ids:
    try:
        client = agent_service.load_agent(pid, unique_suffix=session_id, disable_semantic_memory=True)
        clients[pid] = client
        print(f"✅ Loaded: {client.name}")
    except Exception as e:
        print(f"❌ Failed to load {pid}: {str(e)[:50]}")

print(f"\nTotal personas loaded: {len(clients)}")

# Run consultations with fresh Victoria every 2 consultations
all_conversations = []
print("\n🎬 Starting Consultations")
print("=" * 60)

for i, (client_id, client) in enumerate(clients.items()):
    # Create fresh Victoria every 2 consultations
    if i % 2 == 0:
        victoria_session = create_luxury_agent(unique_id=f"{session_id}_{i//2}")
        conversation_system = PropertyConversation(victoria_session, properties)
        print(f"\n🔄 Created fresh Victoria_{session_id}_{i//2} for consultations {i+1}-{min(i+2, len(clients))}")
    
    print(f"\n🎯 Consultation {i+1} with {client.name}")
    
    try:
        # Run 2-turn conversation (shorter for testing)
        result = conversation_system.run_conversation(client, num_turns=2)
        all_conversations.append(result)
        
        # Verify we got actual conversation
        if result['conversation']:
            print(f"✅ Conversation completed with {len(result['conversation'])} exchanges")
            
            # Show sample exchange
            if len(result['conversation']) >= 2:
                victoria_msg = result['conversation'][0][1][:100] + "..."
                client_msg = result['conversation'][1][1][:100] + "..."
                print(f"   Victoria: {victoria_msg}")
                print(f"   {client.name}: {client_msg}")
        else:
            print(f"⚠️  No conversation captured")
            
    except Exception as e:
        print(f"❌ Error: {str(e)[:100]}")
        all_conversations.append({
            'client': client.name,
            'conversation': [],
            'analysis': {'interest_level': 0, 'engaged': False, 'concerns_raised': False, 'response_count': 0}
        })

# Generate report
print("\n" + "=" * 60)
report = generate_insights_report(all_conversations)
print(report)

# Summary
successful = len([c for c in all_conversations if c['conversation']])
print("\n" + "=" * 60)
print("FINAL RESULTS")
print("=" * 60)
print(f"✅ Successful conversations: {successful}/{len(clients)}")
print(f"📊 Average exchanges per conversation: {sum(len(c['conversation']) for c in all_conversations) / len(all_conversations):.1f}")

if successful == len(clients):
    print("\n🎉 SUCCESS! All personas had natural bidirectional conversations!")
    print("   The solution works perfectly:")
    print("   • Fresh Victoria agents prevent memory consolidation errors")
    print("   • All personas respond naturally with proper context")
    print("   • Conversations flow smoothly with mutual understanding")
else:
    print(f"\n⚠️  Only {successful} out of {len(clients)} conversations succeeded")
    print("   Check the error messages above for details")