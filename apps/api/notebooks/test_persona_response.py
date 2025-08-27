#!/usr/bin/env python3
"""Test script to diagnose why personas aren't responding"""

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
from tinytroupe import control

print("=" * 60)
print("TESTING PERSONA RESPONSE CAPABILITY")
print("=" * 60)

# Test 1: Create a simple persona and test act()
print("\n1. Testing simple persona creation and act():")
print("-" * 40)

simple_persona = TinyPerson(name="Test Person")
simple_persona.define("occupation", "Test Subject")
simple_persona.define("personality", "Friendly and talkative")

# Give it a simple prompt
simple_persona.listen("Hello! Please introduce yourself briefly.")

try:
    response = simple_persona.act()
    print(f"✅ Simple persona responded: {response}")
except Exception as e:
    print(f"❌ Simple persona failed: {e}")

# Test 2: Load a persona from JSON and test
print("\n2. Testing loaded persona from JSON:")
print("-" * 40)

try:
    from src.services.agent_service import AgentService
    
    agent_specs_path = str(root_dir / "packages" / "tinytroupe-original" / "examples" / "agents")
    agent_service = AgentService(agent_specs_path)
    
    # Load Tony Parker
    tony = agent_service.load_agent('tony_parker', unique_suffix='test123', disable_semantic_memory=True)
    print(f"✅ Loaded: {tony.name}")
    
    # Give Tony a prompt
    tony.listen("Hello Tony! Tell me about your interests in real estate.")
    
    print("Calling tony.act()...")
    response = tony.act()
    print(f"✅ Tony responded: {response}")
    
except Exception as e:
    print(f"❌ Tony loading/response failed: {e}")
    import traceback
    traceback.print_exc()

# Test 3: Check the actual conversation flow
print("\n3. Testing conversation between two agents:")
print("-" * 40)

agent1 = TinyPerson(name="Agent 1")
agent1.define("personality", "Helpful real estate agent")

agent2 = TinyPerson(name="Agent 2") 
agent2.define("personality", "Interested home buyer")

# Agent 1 speaks first
agent1.listen("You're meeting with a potential client. Greet them warmly.")
print("Agent 1 acting...")
response1 = agent1.act()
print(f"Agent 1 said: {response1}")

# Extract the actual speech content (simplified)
if response1:
    speech1 = str(response1)
    if "[TALK]" in speech1:
        speech1 = speech1.split("[TALK]")[1].split("[DONE]")[0].strip()
    
    # Agent 2 responds
    agent2.listen(f"A real estate agent just said to you: '{speech1}'. Respond naturally.")
    print("\nAgent 2 acting...")
    response2 = agent2.act()
    print(f"Agent 2 said: {response2}")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)