# TinyTroupe Exploration Notebooks

This directory contains three comprehensive Jupyter notebooks for exploring and experimenting with TinyTroupe using your API's agent personas and services.

## 📚 Notebooks Overview

### 1. `01_basic_tinytroupe_exploration.ipynb`
**Level**: Beginner
**Focus**: Core TinyTroupe concepts and basic operations

**What you'll learn**:
- Loading pre-configured agents (Lisa, Oscar, Marcos)
- Basic agent interactions and persona-driven responses
- Creating environments for multi-agent simulations
- Extracting structured insights from conversations
- Understanding episodic and semantic memory systems
- Customizing agent behavior with personality fragments

**Key Features**:
- Session isolation for concurrent runs
- Working with professional personas (Lisa, Oscar, Marcos)
- Exploring high net worth athlete personas
- Memory system exploration

### 2. `02_advanced_simulations_with_services.ipynb`
**Level**: Advanced
**Focus**: Using your API's service layer for complex simulations

**What you'll learn**:
- Managed simulations with SimulationService
- Focus groups with multiple athlete personas
- A/B testing using InterventionService
- Population generation and management
- Complex multi-step research workflows
- Session and cache management patterns

**Key Features**:
- All 11 API services integration
- Real athlete persona focus groups
- A/B testing for messaging effectiveness
- Multi-service workflow composition
- Production-ready patterns

### 3. `03_luxury_real_estate_market_research.ipynb`
**Level**: Applied Research
**Focus**: Real-world market research using athlete personas

**What you'll learn**:
- Property type preference analysis
- Luxury amenity importance research
- Price sensitivity testing
- Investment vs lifestyle decision factors
- Market segmentation analysis
- Custom property evaluation workflows

**Key Features**:
- High net worth athlete buyer segments
- Property evaluation scenarios
- Price point A/B testing
- Market research report generation
- Actionable business insights

## 🚀 Getting Started

### Prerequisites
1. Ensure your TinyTroupe API is properly configured
2. Have OpenAI API key set up in your environment
3. Python environment with required packages installed

### Running the Notebooks

1. **Navigate to notebooks directory**:
   ```bash
   cd apps/api/notebooks
   ```

2. **Start Jupyter**:
   ```bash
   jupyter notebook
   ```

3. **Open and run notebooks in order**:
   - Start with `01_basic_tinytroupe_exploration.ipynb`
   - Progress to `02_advanced_simulations_with_services.ipynb`
   - Apply concepts in `03_luxury_real_estate_market_research.ipynb`

## 🎯 Your Unique Agent Personas

The notebooks work with your specific agent ecosystem:

### Professional Agents
- **Lisa Carter** - Data Scientist (Marketing & Health-conscious)
- **Oscar Rodriguez** - Architect (Design & Sustainability)
- **Marcos Almeida** - Physician (Neurology & Analytics)

### High Net Worth Athletes (13 personas)
- **NBA**: Tony Parker, Channing Frye
- **NHL**: Wayne Gretzky, Carey Price, Jason Arnott  
- **NFL**: Kenny Pickett, Brian Griese, Derrick Johnson, Brandon McManus
- **Olympic**: Tessa Virtue, Eric Lamaze
- **Real Estate**: David Chen (Mogul)

Each persona has:
- Authentic backgrounds and expertise areas
- Specific luxury preferences and investment criteria
- Unique perspectives on property features and amenities
- Realistic decision-making patterns

## 🔧 Technical Features

### Session Isolation
Each notebook run gets unique session IDs to prevent agent conflicts:
```python
session_id = str(uuid.uuid4())
agent = agent_service.load_agent('tony_parker', unique_suffix=session_id)
```

### Path Management
Robust path resolution works from any execution context:
```python
notebook_dir = Path(__file__).parent if '__file__' in globals() else Path.cwd()
root_dir = api_dir.parent.parent
agent_specs_path = str(root_dir / "packages" / "tinytroupe-original" / "examples" / "agents")
```

### Service Integration
Full integration with your production API services:
- AgentService - Agent loading and management
- SimulationService - Managed conversations
- ResearchService - Structured market research
- InterventionService - A/B testing capabilities
- CacheService - Session management

## 💡 Key Learning Objectives

1. **Understanding Agent Behavior**: How personas drive realistic responses
2. **Simulation Architecture**: Session isolation and concurrent operations  
3. **Research Methodology**: Extracting insights from unstructured interactions
4. **Market Applications**: Real-world business intelligence scenarios
5. **Production Patterns**: API service integration and best practices

## 🎪 Example Use Cases

### Market Research
- Property preference analysis by buyer segment
- Amenity importance ranking
- Price sensitivity testing
- Brand messaging effectiveness

### Product Development
- Feature prioritization based on user personas
- User experience testing with diverse perspectives
- Investment criteria identification
- Market segmentation validation

### Business Intelligence
- Customer segment analysis
- Competitive positioning research
- Pricing strategy development
- Product-market fit evaluation

## 🛠️ Troubleshooting

### Common Issues

1. **Agent Loading Errors**: Ensure OpenAI API key is configured
2. **Path Issues**: Run notebooks from the `apps/api/notebooks/` directory
3. **Import Errors**: Verify all API services are installed and paths are correct
4. **Memory Issues**: Restart Jupyter kernel if agents seem to retain unexpected state

### Debug Tips
- Check the debug output showing resolved paths
- Verify agent files exist in the expected locations
- Monitor API rate limits during longer simulations
- Use session IDs consistently within each notebook

## 📖 Learning Path

1. **Start Simple** - Run basic interactions in Notebook 1
2. **Add Complexity** - Explore services and workflows in Notebook 2  
3. **Apply Knowledge** - Conduct real research in Notebook 3
4. **Experiment** - Modify scenarios and create your own use cases

Each notebook builds on previous concepts while introducing new patterns and capabilities. The progression from basic agent interactions to complex market research workflows mirrors real-world application development.

## 🔍 Next Steps

After mastering these notebooks, consider:
- Creating custom agent personas for your specific use cases
- Building domain-specific research workflows
- Integrating TinyTroupe patterns into your applications
- Developing automated research pipelines
- Scaling simulations for larger populations

The notebooks provide a foundation for understanding both TinyTroupe's capabilities and how your API enhances them for production use.