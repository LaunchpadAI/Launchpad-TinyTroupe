# TinyTroupe Notebooks Setup Guide

## Quick Start

### 1. Set Your OpenAI API Key

The notebooks require an OpenAI API key to work. Set it in your environment:

**Option A: Environment Variable**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

**Option B: .env File**
Create a `.env` file in your project root:
```bash
# In /path/to/Launchpad-TinyTroupe/.env
OPENAI_API_KEY=your-api-key-here
```

### 2. Start Jupyter

From the notebooks directory:
```bash
cd apps/api/notebooks
jupyter notebook
```

### 3. Run the First Notebook

Open `01_basic_tinytroupe_exploration.ipynb` and run the cells in order.

## Configuration Fixed

The notebooks now include:

### ✅ Corrected OpenAI Settings
- `max_tokens = 16384` (instead of 32000) for gpt-4o-mini compatibility
- Local `config.ini` file with proper settings
- Automatic API key detection and configuration

### ✅ Robust Path Resolution
- Works regardless of working directory
- Finds agent files in correct locations
- Handles both relative and absolute paths

### ✅ Error Handling
- Graceful handling of API failures
- Clear error messages and troubleshooting tips
- Safe loading of agents with fallbacks

## Troubleshooting

### Issue: "max_tokens is too large" error
**Solution**: ✅ Fixed - notebooks now use correct token limits

### Issue: "Agent not found" errors
**Solution**: ✅ Fixed - paths correctly resolve to agent files

### Issue: Agents return None responses
**Cause**: Missing or invalid OpenAI API key
**Solution**: Set OPENAI_API_KEY environment variable

### Issue: Import errors
**Solution**: Run notebooks from `apps/api/notebooks/` directory

## Verification

Run this test in a notebook cell to verify setup:

```python
import os
from pathlib import Path

# Check API key
api_key = os.getenv("OPENAI_API_KEY")
print(f"API Key: {'✅ Found' if api_key else '❌ Missing'}")

# Check paths
notebook_dir = Path.cwd()
root_dir = notebook_dir.parent.parent.parent
agent_path = root_dir / "packages" / "tinytroupe-original" / "examples" / "agents"
print(f"Agent files: {'✅ Found' if agent_path.exists() else '❌ Missing'}")

# Check config
config_path = notebook_dir / "config.ini"
print(f"Config file: {'✅ Found' if config_path.exists() else '❌ Missing'}")
```

## What's Fixed

1. **Token Limits**: Reduced max_tokens from 32000 to 16384 for gpt-4o-mini
2. **Path Resolution**: Robust path finding that works from notebook context
3. **Config File**: Local config.ini with correct settings
4. **Error Handling**: Graceful failures with helpful messages
5. **API Key Management**: Automatic detection and configuration

Your notebooks should now work correctly! 🎉