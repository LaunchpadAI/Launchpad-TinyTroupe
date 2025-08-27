#!/usr/bin/env python3
"""Test that personas now show distinct preferences and get different recommendations"""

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

from tinytroupe.agent import TinyPerson
from real_estate_helper import (
    create_luxury_properties, 
    create_luxury_agent,
    PropertyConversation,
    match_properties_to_preferences
)

print("=" * 60)
print("TESTING DISTINCT PERSONA BEHAVIORS")
print("=" * 60)

# Create properties
properties = create_luxury_properties()

# Create three distinct test personas
session_id = str(uuid.uuid4())[:8]

print("\n📋 Creating Distinct Personas:")
print("-" * 40)

# Tony - Mediterranean lover
tony = TinyPerson(name=f"Tony_{session_id}")
tony.define("occupation", "Former NBA Player")
tony.define("interests", ["luxury real estate", "entertainment", "wine", "European culture"])
tony.define("real_estate_preferences", "Mediterranean and European architecture, privacy, entertainment spaces, wine collection")
tony.define("personality", "Sophisticated, warm, appreciates fine details")
print("✅ Tony: Mediterranean/European style, wine enthusiast")

# Wayne - Traditional family man  
wayne = TinyPerson(name=f"Wayne_{session_id}")
wayne.define("occupation", "Hockey Legend")
wayne.define("interests", ["family", "traditional luxury", "privacy", "outdoor activities"])
wayne.define("real_estate_preferences", "Traditional luxury, family-oriented spaces, mountain or lakefront views, privacy")
wayne.define("personality", "Down-to-earth, family-focused, traditional values")
print("✅ Wayne: Traditional style, family-oriented, mountain lover")

# Tessa - Modern urbanite
tessa = TinyPerson(name=f"Tessa_{session_id}")
tessa.define("occupation", "Olympic Ice Dancer")
tessa.define("interests", ["fitness", "modern design", "urban living", "wellness"])
tessa.define("real_estate_preferences", "Modern contemporary design, fitness amenities, city views, smart home technology")
tessa.define("personality", "Energetic, health-conscious, appreciates modern aesthetics")
print("✅ Tessa: Modern style, wellness-focused, urban preference")

# Run short conversations
personas = [("Tony", tony), ("Wayne", wayne), ("Tessa", tessa)]
results = []

print("\n🎬 Running Consultations")
print("=" * 60)

for name, persona in personas:
    print(f"\n🎯 {name}'s Consultation:")
    
    # Create fresh Victoria
    victoria = create_luxury_agent(unique_id=f"{session_id}_{name}")
    conversation_system = PropertyConversation(victoria, properties)
    
    try:
        # Run 1-turn conversation (just to get preferences out)
        result = conversation_system.run_conversation(persona, num_turns=1)
        results.append((name, result))
        
        # Show what was detected
        analysis = result.get('analysis', {})
        if 'mentioned_features' in analysis:
            print(f"   Detected interests: {', '.join(analysis['mentioned_features'])}")
        
    except Exception as e:
        print(f"   Error: {str(e)[:50]}")
        results.append((name, None))

# Analyze differences
print("\n" + "=" * 60)
print("📊 PROPERTY RECOMMENDATIONS COMPARISON")
print("=" * 60)

for name, result in results:
    if result:
        analysis = result.get('analysis', {})
        print(f"\n{name}:")
        
        # Get personalized matches
        if 'preferences' in analysis:
            matches = match_properties_to_preferences(
                properties,
                analysis['preferences'],
                analysis.get('interest_level', 5)
            )
            
            if matches:
                for prop in matches[:2]:
                    # Highlight matching features
                    features = []
                    if 'Mediterranean' in prop.style and name == "Tony":
                        features.append("✓ Mediterranean")
                    if 'Traditional' in prop.style and name == "Wayne":
                        features.append("✓ Traditional")
                    if 'Modern' in prop.style and name == "Tessa":
                        features.append("✓ Modern")
                    if 'wine' in str(prop.key_features).lower() and name == "Tony":
                        features.append("✓ Wine cellar")
                    if 'mountain' in prop.views.lower() and name == "Wayne":
                        features.append("✓ Mountain views")
                    if 'city' in prop.views.lower() and name == "Tessa":
                        features.append("✓ City views")
                        
                    feature_str = f" {' '.join(features)}" if features else ""
                    print(f"  • {prop.name}{feature_str}")
            else:
                print("  • No matches found")

print("\n" + "=" * 60)
print("✨ KEY INSIGHTS:")
print("-" * 40)

# Check if recommendations are different
all_recommendations = []
for name, result in results:
    if result and 'analysis' in result and 'preferences' in result['analysis']:
        matches = match_properties_to_preferences(
            properties,
            result['analysis']['preferences'],
            result['analysis'].get('interest_level', 5)
        )
        if matches:
            all_recommendations.append(set(p.name for p in matches[:2]))

if len(all_recommendations) >= 2:
    overlap = all_recommendations[0].intersection(*all_recommendations[1:])
    if not overlap:
        print("✅ SUCCESS: Each persona received completely different recommendations!")
    elif len(overlap) < 2:
        print("✅ Good: Personas received mostly different recommendations")
        print(f"   Only {len(overlap)} property overlapped: {overlap}")
    else:
        print("⚠️  Warning: Significant overlap in recommendations")
        print(f"   Shared properties: {overlap}")
else:
    print("⚠️  Could not compare recommendations")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)