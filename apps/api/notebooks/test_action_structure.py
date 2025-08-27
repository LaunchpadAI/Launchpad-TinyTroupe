#!/usr/bin/env python3
"""Test to understand the exact structure of TinyPerson actions"""

import sys
import os
from pathlib import Path
import dotenv
import json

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

print("=" * 60)
print("TESTING ACTION STRUCTURE")
print("=" * 60)

# Create a simple persona
persona = TinyPerson(name="Test Agent")
persona.define("personality", "Friendly")

# Give it a prompt
persona.listen("Hello! Please say something nice.")

# Get actions with return_actions=True
print("\n1. Testing act(return_actions=True):")
print("-" * 40)
actions = persona.act(return_actions=True)
print(f"Type of returned value: {type(actions)}")
print(f"Returned value: {actions}")

# Check the action buffer
print("\n2. Testing pop_latest_actions():")
print("-" * 40)
buffer_actions = persona.pop_latest_actions()
print(f"Type of buffer: {type(buffer_actions)}")
print(f"Number of actions in buffer: {len(buffer_actions)}")

if buffer_actions:
    for i, action in enumerate(buffer_actions):
        print(f"\nAction {i}:")
        print(f"  Type: {type(action)}")
        if isinstance(action, dict):
            print(f"  Keys: {action.keys()}")
            print(f"  Full action: {json.dumps(action, indent=2)}")
        else:
            print(f"  Value: {action}")

# Try again to see the pattern
print("\n3. Second test with fresh interaction:")
print("-" * 40)
persona2 = TinyPerson(name="Agent Two")
persona2.define("personality", "Professional")
persona2.listen("Tell me about yourself briefly.")

# First try with return_actions
actions2 = persona2.act(return_actions=True)
print(f"act(return_actions=True) returned: {actions2}")

# Then check buffer (should be empty if return_actions worked)
buffer2 = persona2.pop_latest_actions()
print(f"Buffer after return_actions=True: {buffer2}")

# Now try without return_actions to see if buffer fills
print("\n4. Testing without return_actions:")
print("-" * 40)
persona3 = TinyPerson(name="Agent Three")
persona3.define("personality", "Enthusiastic")
persona3.listen("What do you think about real estate?")
result = persona3.act()  # No return_actions
print(f"act() returned: {result}")

buffer3 = persona3.pop_latest_actions()
print(f"Buffer after act(): {buffer3}")
if buffer3:
    for action in buffer3:
        if isinstance(action, dict):
            print(f"Action structure: {json.dumps(action, indent=2)}")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)