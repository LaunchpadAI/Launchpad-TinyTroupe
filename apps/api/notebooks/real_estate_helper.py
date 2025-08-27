"""
Luxury Real Estate Simulation Helper Functions
This module contains all utility functions for running luxury real estate agent-to-persona simulations.
"""

import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
import pandas as pd
from pathlib import Path

# TinyTroupe imports
from tinytroupe.agent import TinyPerson
from tinytroupe.extraction import ResultsExtractor


@dataclass
class LuxuryProperty:
    """Represents a luxury real estate listing with rich descriptions"""
    id: str
    name: str
    price: float  # in millions
    location: str
    type: str
    bedrooms: int
    bathrooms: float
    sqft: int
    lot_size: float  # in acres
    style: str
    key_features: List[str]
    special_amenities: List[str]
    views: str
    privacy_score: int  # 1-10
    
    def to_summary(self) -> str:
        """Create a brief summary for agent context"""
        return f"{self.name} (${self.price}M): {self.sqft:,} sq ft {self.style} in {self.location.split(',')[0]} with {', '.join(self.key_features[:2])}"


def create_luxury_properties() -> List[LuxuryProperty]:
    """Create the portfolio of 10 luxury properties"""
    return [
        LuxuryProperty(
            id="BEL001",
            name="Bel Air Ultra-Modern Estate",
            price=45.0,
            location="Bel Air, Los Angeles, CA",
            type="Estate",
            bedrooms=8,
            bathrooms=12.5,
            sqft=28000,
            lot_size=2.5,
            style="Ultra-Modern with Japanese minimalism",
            key_features=[
                "360-degree city and ocean views",
                "Professional recording studio",
                "20-car showroom garage",
                "Wellness center with cryo-chamber",
                "Private helipad"
            ],
            special_amenities=[
                "IMAX home theater",
                "NFT art gallery",
                "3,000-bottle wine cellar"
            ],
            views="Panoramic city, ocean, and mountains",
            privacy_score=9
        ),
        
        LuxuryProperty(
            id="MIA002",
            name="Star Island Mediterranean Palace",
            price=38.5,
            location="Star Island, Miami Beach, FL",
            type="Waterfront Estate",
            bedrooms=10,
            bathrooms=14,
            sqft=20000,
            lot_size=1.3,
            style="Mediterranean Revival",
            key_features=[
                "250 feet of water frontage",
                "Deep-water mega yacht dock",
                "Resort-style pool with grotto",
                "Private beach access",
                "Hurricane-resistant construction"
            ],
            special_amenities=[
                "Guest house",
                "Rooftop terrace with hot tub",
                "Summer kitchen"
            ],
            views="Biscayne Bay and Miami skyline",
            privacy_score=10
        ),
        
        LuxuryProperty(
            id="NYC003",
            name="Central Park Tower Penthouse",
            price=65.0,
            location="Central Park South, New York, NY",
            type="Penthouse",
            bedrooms=5,
            bathrooms=6.5,
            sqft=12000,
            lot_size=0,
            style="Contemporary Sky Residence",
            key_features=[
                "1,400 feet above Central Park",
                "Floor-to-ceiling windows",
                "Private elevator landing",
                "Central Park Club membership",
                "White-glove building services"
            ],
            special_amenities=[
                "100,000 sq ft of amenities",
                "Michelin-starred restaurant access",
                "Private wine storage"
            ],
            views="Central Park, Hudson River, city skyline",
            privacy_score=8
        ),
        
        LuxuryProperty(
            id="ASP004",
            name="Aspen Mountain Chalet",
            price=28.0,
            location="Red Mountain, Aspen, CO",
            type="Mountain Estate",
            bedrooms=7,
            bathrooms=9,
            sqft=15000,
            lot_size=4.2,
            style="Contemporary Alpine",
            key_features=[
                "Ski-in/ski-out access",
                "Stone fireplace throughout",
                "Indoor lap pool and spa",
                "Wine cave for 1,500 bottles",
                "Geothermal heating"
            ],
            special_amenities=[
                "Private ski locker room",
                "Home theater",
                "Heated driveway"
            ],
            views="Elk Mountains and ski slopes",
            privacy_score=9
        ),
        
        LuxuryProperty(
            id="HAM005",
            name="Hamptons Oceanfront Compound",
            price=52.0,
            location="Further Lane, East Hampton, NY",
            type="Oceanfront Estate",
            bedrooms=11,
            bathrooms=15,
            sqft=18000,
            lot_size=6.5,
            style="Traditional Shingle",
            key_features=[
                "400 feet of ocean frontage",
                "Private beach access",
                "Tennis court with pavilion",
                "8-car garage",
                "Pool house with kitchen"
            ],
            special_amenities=[
                "Staff quarters",
                "Gym with ocean views",
                "Library with custom millwork"
            ],
            views="Atlantic Ocean and dunes",
            privacy_score=10
        ),
        
        LuxuryProperty(
            id="NAP006",
            name="Napa Valley Wine Estate",
            price=35.0,
            location="St. Helena, Napa Valley, CA",
            type="Vineyard Estate",
            bedrooms=6,
            bathrooms=8,
            sqft=12000,
            lot_size=40.0,
            style="Tuscan-inspired",
            key_features=[
                "20 acres producing vineyard",
                "Commercial wine production",
                "10,000-bottle wine cave",
                "Olive grove with 200 trees",
                "Infinity pool overlooking vines"
            ],
            special_amenities=[
                "Guest house",
                "Tasting room",
                "Outdoor pizza oven"
            ],
            views="Vineyard and mountains",
            privacy_score=10
        ),
        
        LuxuryProperty(
            id="MAL007",
            name="Malibu Glass House",
            price=42.0,
            location="Point Dume, Malibu, CA",
            type="Ocean View Estate",
            bedrooms=6,
            bathrooms=9,
            sqft=11000,
            lot_size=1.8,
            style="Contemporary Glass House",
            key_features=[
                "Disappearing glass walls",
                "Infinity pool floating above ocean",
                "Private beach trail",
                "Tesla solar roof",
                "Wellness center with yoga studio"
            ],
            special_amenities=[
                "Outdoor amphitheater",
                "Art gallery",
                "Smart home automation"
            ],
            views="180-degree ocean and coastline",
            privacy_score=8
        ),
        
        LuxuryProperty(
            id="DAL008",
            name="Dallas Modern Manor",
            price=22.5,
            location="Preston Hollow, Dallas, TX",
            type="Estate",
            bedrooms=8,
            bathrooms=11,
            sqft=22000,
            lot_size=2.3,
            style="Transitional Modern",
            key_features=[
                "Resort pool with lazy river",
                "Indoor basketball court",
                "6-car air-conditioned garage",
                "Two-story foyer",
                "Guest house"
            ],
            special_amenities=[
                "Wine room",
                "Putting green",
                "Executive office"
            ],
            views="Manicured gardens",
            privacy_score=9
        ),
        
        LuxuryProperty(
            id="CHI009",
            name="Chicago Gold Coast Mansion",
            price=18.0,
            location="Gold Coast, Chicago, IL",
            type="Historic Mansion",
            bedrooms=7,
            bathrooms=9,
            sqft=15000,
            lot_size=0.5,
            style="Beaux-Arts",
            key_features=[
                "Original 1899 architecture",
                "Gold leaf ballroom ceiling",
                "Mahogany library",
                "Rooftop terrace",
                "Private elevator"
            ],
            special_amenities=[
                "Wine cellar",
                "4-car garage",
                "Formal dining for 20"
            ],
            views="Lake Michigan and skyline",
            privacy_score=7
        ),
        
        LuxuryProperty(
            id="SEA010",
            name="Seattle Tech Estate",
            price=26.0,
            location="Mercer Island, WA",
            type="Smart Home Estate",
            bedrooms=6,
            bathrooms=8,
            sqft=14000,
            lot_size=1.2,
            style="Pacific Northwest Contemporary",
            key_features=[
                "270 feet waterfront",
                "AI home automation",
                "10Gb fiber data center",
                "Private dock with boat lift",
                "Tesla Solar Glass roof"
            ],
            special_amenities=[
                "Indoor sports court",
                "Recording studio",
                "8-car climate garage"
            ],
            views="Lake Washington and Seattle skyline",
            privacy_score=9
        )
    ]


def create_luxury_agent(unique_id: str = None) -> TinyPerson:
    """Create Victoria Sterling, the luxury real estate agent
    
    Args:
        unique_id: Optional unique identifier to append to the name to avoid conflicts
    """
    
    # Get properties for context
    properties = create_luxury_properties()
    property_context = "You are familiar with these luxury properties in your portfolio:\n\n"
    
    for prop in properties:
        property_context += f"• {prop.to_summary()}\n"
    
    property_context += "\nReference these naturally when relevant to client needs."
    
    # Create the agent using simpler constructor with optional unique ID
    agent_name = f"Victoria Sterling_{unique_id}" if unique_id else "Victoria Sterling"
    victoria = TinyPerson(name=agent_name)
    
    # Define her characteristics
    victoria.define("age", 42)
    victoria.define("occupation", "Luxury Real Estate Agent at Sterling Properties")
    victoria.define("nationality", "American")
    victoria.define("residence", "Beverly Hills, CA")
    
    victoria.define("education", "MBA from Wharton, Bachelor's in Architecture from USC")
    
    victoria.define("personality_traits", [
        "Sophisticated and warm",
        "Genuinely passionate about architecture",
        "Expert at reading people's unspoken needs",
        "Never pushy but always enthusiastic"
    ])
    
    victoria.define("speech_patterns", {
        "opening_phrases": ["Let me tell you", "What's fascinating", "I have to say"],
        "verbal_tics": ["absolutely", "certainly", "you know"],
        "confidence_markers": ["In my 18 years", "I've seen this before"],
        "story_starters": ["I had a client once who", "This reminds me of"]
    })
    
    victoria.define("professional_expertise", property_context)
    
    victoria.define("beliefs", [
        "Every property has a personality that needs the right owner",
        "Luxury real estate is about lifestyle transformation",
        "Trust is more valuable than any single deal"
    ])
    
    victoria.define("style", 
        "You speak naturally and conversationally, sharing your expertise through stories and genuine enthusiasm. "
        "You reference properties organically based on what clients share about their needs and dreams."
    )
    
    return victoria


class PropertyConversation:
    """Manages natural conversations between agent and clients"""
    
    def __init__(self, agent: TinyPerson, properties: List[LuxuryProperty]):
        self.agent = agent
        self.properties = properties
        self.conversations = []
        self.extractor = ResultsExtractor()
    
    def start_conversation(self, client: TinyPerson, scenario: str = "initial meeting") -> str:
        """Generate opening for conversation"""
        if scenario == "initial meeting":
            return f"You're meeting with {client.name} to discuss luxury real estate. Start with a warm greeting and learn about their needs."
        elif scenario == "property discussion":
            return f"You're discussing specific properties with {client.name}. Share relevant options based on their lifestyle."
        else:
            return f"Continue the conversation naturally with {client.name}."
    
    def run_conversation(self, client: TinyPerson, num_turns: int = 3) -> Dict[str, Any]:
        """Run a multi-turn conversation"""
        
        print(f"\n🏡 Property Consultation")
        print(f"Agent: {self.agent.name}")
        print(f"Client: {client.name}")
        print("=" * 50)
        
        conversation_history = []
        client_responses = []
        
        # Clear any previous actions and reset episodic memory to avoid consolidation issues
        try:
            self.agent.pop_latest_actions()
            client.pop_latest_actions()
            
            # Clear episodic memory to prevent consolidation errors
            if hasattr(self.agent, '_episodic_memory'):
                # Keep only the initial memory, clear the rest
                if len(self.agent._episodic_memory) > 5:
                    self.agent._episodic_memory = self.agent._episodic_memory[:5]
            
            # Also clear current messages to avoid accumulation
            if hasattr(self.agent, 'current_messages'):
                # Keep only system message if present
                if self.agent.current_messages:
                    system_msg = [msg for msg in self.agent.current_messages if msg.get('role') == 'system']
                    self.agent.current_messages = system_msg if system_msg else []
        except:
            pass
        
        for turn in range(num_turns):
            print(f"\n💬 Exchange {turn + 1}:")
            print("-" * 40)
            
            # Agent speaks first
            if turn == 0:
                # Initial greeting from agent
                agent_prompt = f"You're meeting with {client.name} to discuss luxury real estate. Start with a warm greeting and learn about their needs."
                self.agent.listen(agent_prompt)
            else:
                # Agent continues based on client's last response
                if client_responses:
                    agent_prompt = f"The client ({client.name}) just said: '{client_responses[-1]}'. Continue the conversation naturally, responding to their specific needs and interests."
                    self.agent.listen(agent_prompt)
            
            # Get agent's response with return_actions=True
            try:
                agent_actions = self.agent.act(return_actions=True)
            except AttributeError as e:
                if "Document" in str(e):
                    # Memory consolidation issue - try without return_actions
                    print(f"⚠️  Memory issue detected, using fallback...")
                    self.agent.act()
                    agent_actions = None
                else:
                    raise
            
            # Extract speech from agent's actions
            agent_text = None
            if agent_actions:
                for action in agent_actions:
                    if action and isinstance(action, dict) and 'action' in action:
                        if action['action'].get('type') == 'TALK':
                            agent_text = action['action'].get('content', '')
                            break
            
            # Fallback: try the buffer (which always gets populated)
            if not agent_text:
                actions_buffer = self.agent.pop_latest_actions()
                for action in actions_buffer:
                    if action and isinstance(action, dict) and action.get('type') == 'TALK':
                        agent_text = action.get('content', '')
                        break
            
            if agent_text:
                print(f"🏠 Victoria: {agent_text}")
                conversation_history.append(("Victoria", agent_text))
                
                # Client responds to what the agent said
                client_prompt = f"Victoria Sterling (luxury real estate agent) just said to you: '{agent_text}'. Respond naturally based on your interests and personality."
                client.listen(client_prompt)
                
                # Get client's response with return_actions=True
                try:
                    client_actions = client.act(return_actions=True)
                except AttributeError as e:
                    if "Document" in str(e):
                        # Memory consolidation issue - try without return_actions
                        print(f"⚠️  Memory issue on client, using fallback...")
                        client.act()
                        client_actions = None
                    else:
                        raise
                
                # Extract speech from client's actions
                client_text = None
                if client_actions:
                    for action in client_actions:
                        if action and isinstance(action, dict) and 'action' in action:
                            if action['action'].get('type') == 'TALK':
                                client_text = action['action'].get('content', '')
                                break
                
                # Fallback: try the buffer (which always gets populated)
                if not client_text:
                    actions_buffer = client.pop_latest_actions()
                    for action in actions_buffer:
                        if action and isinstance(action, dict) and action.get('type') == 'TALK':
                            client_text = action.get('content', '')
                            break
                
                if client_text:
                    print(f"\n💼 {client.name}: {client_text}")
                    conversation_history.append((client.name, client_text))
                    client_responses.append(client_text)
        
        # Analyze conversation
        return {
            'client': client.name,
            'conversation': conversation_history,
            'analysis': self.analyze_conversation(client.name, client_responses)
        }
    
    def _extract_speech(self, action_response) -> str:
        """Extract the actual speech from a TinyPerson action response"""
        # Convert to string and clean up the response
        response_str = str(action_response)
        
        # Look for common action patterns
        if "[TALK]" in response_str:
            # Extract content after [TALK]
            parts = response_str.split("[TALK]")
            if len(parts) > 1:
                speech = parts[1].split("[DONE]")[0].strip()
                # Remove leading > if present
                if speech.startswith(">"):
                    speech = speech[1:].strip()
                return speech
        
        # Fallback: clean up the raw response
        cleaned = response_str.replace("[DONE]", "").strip()
        if "acts:" in cleaned:
            cleaned = cleaned.split("acts:")[-1].strip()
        
        return cleaned
    
    def analyze_conversation(self, client_name: str, responses: List[str]) -> Dict[str, Any]:
        """Extract insights and preferences from conversation"""
        
        combined = " ".join(responses).lower()
        
        # More nuanced interest analysis
        high_interest_words = ['love', 'perfect', 'amazing', 'exactly', 'fantastic', 'dream', 'absolutely']
        medium_interest_words = ['interested', 'nice', 'good', 'like', 'sounds', 'explore']
        concern_words = ['expensive', 'worried', 'not sure', 'hesitant', 'think about', 'maybe']
        
        high_interest = sum(1 for word in high_interest_words if word in combined)
        medium_interest = sum(1 for word in medium_interest_words if word in combined)
        concerns = sum(1 for word in concern_words if word in combined)
        
        # Extract specific preferences mentioned
        preferences = {
            'modern': 'modern' in combined or 'contemporary' in combined or 'sleek' in combined,
            'traditional': 'traditional' in combined or 'classic' in combined or 'timeless' in combined,
            'mediterranean': 'mediterranean' in combined or 'european' in combined or 'french' in combined,
            'ocean_view': 'ocean' in combined or 'beach' in combined or 'waterfront' in combined,
            'mountain_view': 'mountain' in combined or 'ski' in combined or 'alpine' in combined,
            'city_view': 'city' in combined or 'skyline' in combined or 'urban' in combined,
            'privacy': 'privacy' in combined or 'private' in combined or 'secluded' in combined,
            'entertainment': 'entertainment' in combined or 'party' in combined or 'gathering' in combined,
            'family': 'family' in combined or 'kids' in combined or 'children' in combined,
            'wine': 'wine' in combined or 'cellar' in combined or 'collection' in combined,
            'smart_home': 'smart' in combined or 'tech' in combined or 'automation' in combined,
            'wellness': 'gym' in combined or 'spa' in combined or 'wellness' in combined or 'fitness' in combined
        }
        
        # Calculate interest level with more nuance
        base_score = 5
        base_score += high_interest * 1.5
        base_score += medium_interest * 0.5
        base_score -= concerns * 1
        
        return {
            'client': client_name,
            'interest_level': min(10, max(1, base_score)),
            'engaged': len(combined) > 200,
            'concerns_raised': concerns > 0,
            'response_count': len(responses),
            'preferences': preferences,
            'mentioned_features': [k for k, v in preferences.items() if v]
        }


def match_properties_to_preferences(properties: List[LuxuryProperty], preferences: Dict[str, bool], interest_level: int) -> List[LuxuryProperty]:
    """Match properties based on persona's stated preferences"""
    
    scored_properties = []
    
    for prop in properties:
        score = 0
        
        # Style matching
        if preferences.get('modern') and 'Modern' in prop.style:
            score += 3
        if preferences.get('mediterranean') and ('Mediterranean' in prop.style or 'Tuscan' in prop.style):
            score += 3
        if preferences.get('traditional') and ('Traditional' in prop.style or 'Classic' in prop.style or 'Beaux' in prop.style):
            score += 3
        
        # View matching
        if preferences.get('ocean_view') and ('ocean' in prop.views.lower() or 'beach' in prop.location.lower()):
            score += 2
        if preferences.get('mountain_view') and 'mountain' in prop.views.lower():
            score += 2
        if preferences.get('city_view') and ('city' in prop.views.lower() or 'skyline' in prop.views.lower()):
            score += 2
            
        # Feature matching
        if preferences.get('privacy') and prop.privacy_score >= 9:
            score += 2
        if preferences.get('entertainment') and any('entertainment' in f.lower() or 'theater' in f.lower() for f in prop.key_features):
            score += 2
        if preferences.get('family') and (prop.bedrooms >= 7 or 'family' in str(prop.key_features).lower()):
            score += 2
        if preferences.get('wine') and any('wine' in f.lower() for f in prop.key_features + prop.special_amenities):
            score += 2
        if preferences.get('smart_home') and any('smart' in f.lower() or 'tech' in f.lower() or 'ai' in f.lower() for f in prop.key_features):
            score += 2
        if preferences.get('wellness') and any('gym' in f.lower() or 'spa' in f.lower() or 'wellness' in f.lower() for f in prop.key_features + prop.special_amenities):
            score += 2
            
        # Price adjustment based on interest level
        if interest_level >= 8 and prop.price >= 40:
            score += 1  # High interest can afford premium
        elif interest_level <= 5 and prop.price <= 30:
            score += 1  # Lower interest might prefer lower price
            
        scored_properties.append((score, prop))
    
    # Sort by score and return top matches
    scored_properties.sort(key=lambda x: x[0], reverse=True)
    return [prop for score, prop in scored_properties[:3] if score > 0]  # Return top 3 matches with positive scores


def generate_insights_report(conversations: List[Dict]) -> str:
    """Generate a summary report of all conversations"""
    
    if not conversations:
        return "No conversations to analyze."
    
    report = "📊 LUXURY REAL ESTATE CONSULTATION INSIGHTS\n"
    report += "=" * 50 + "\n\n"
    
    # Extract analysis from each conversation
    analyses = [c.get('analysis', c) for c in conversations]
    
    # Summary stats
    avg_interest = sum(a['interest_level'] for a in analyses) / len(analyses)
    high_interest = [c for c in conversations if c.get('analysis', c)['interest_level'] >= 7]
    
    report += f"Total Consultations: {len(conversations)}\n"
    report += f"Average Interest Level: {avg_interest:.1f}/10\n"
    report += f"High Interest Clients: {len(high_interest)}\n\n"
    
    # Individual summaries
    report += "CLIENT SUMMARIES:\n"
    report += "-" * 30 + "\n"
    
    for conv in conversations:
        analysis = conv.get('analysis', conv)
        report += f"\n{conv['client']}:\n"
        report += f"  • Interest: {analysis['interest_level']}/10\n"
        report += f"  • Engagement: {'High' if analysis['engaged'] else 'Low'}\n"
        report += f"  • Concerns: {'Yes' if analysis['concerns_raised'] else 'No'}\n"
        
        # Add sample dialogue if available
        if 'conversation' in conv and conv['conversation']:
            report += f"  • Sample exchange:\n"
            for speaker, text in conv['conversation'][:1]:  # Show first exchange
                preview = text[:100] + "..." if len(text) > 100 else text
                report += f"    - {speaker}: \"{preview}\"\n"
    
    # Recommendations
    report += "\n\nRECOMMENDATIONS:\n"
    report += "-" * 30 + "\n"
    
    if high_interest:
        report += f"• Focus follow-up on: {', '.join(c['client'] for c in high_interest)}\n"
    
    if avg_interest < 5:
        report += "• Consider adjusting property portfolio or presentation approach\n"
    
    return report