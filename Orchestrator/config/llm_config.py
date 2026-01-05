"""
LLM Configuration for Nexpay DBA AI
Optimized for RTX 5070 Ti (16GB VRAM)
"""

# Available models optimized for 16GB VRAM
LLM_MODELS = {
    # Primary - Best all-rounder for 16GB VRAM
    "qwen2.5:14b": {
        "name": "Qwen 2.5 14B",
        "vram_gb": 12,
        "description": "Bilanciamento perfetto velocità/intelligenza. Ottimo in italiano.",
        "use_case": "chat",
        "recommended": True
    },
    
    # Coding/Reasoning - The "Thinking" Model
    "deepseek-coder-v2:16b": {
        "name": "DeepSeek Coder V2 16B",
        "vram_gb": 14,
        "description": "Modello 'Thinking' avanzato. Eccellente per codice e logica complessa.",
        "use_case": "reasoning",
        "recommended": True
    },
    
    # Pure Coding Alternative
    "qwen2.5-coder:14b": {
        "name": "Qwen 2.5 Coder 14B",
        "vram_gb": 12,
        "description": "Specializzato in generazione codice e SQL.",
        "use_case": "coding",
        "recommended": False
    },
    
    # Lightweight - Fast responses
    "llama3.1:8b": {
        "name": "Llama 3.1 8B",
        "vram_gb": 7,
        "description": "Risposte immediate, basso consumo risorse.",
        "use_case": "fast",
        "recommended": False
    }
}

# Default model for new installations
DEFAULT_MODEL = "qwen2.5:14b"

# Fallback if primary fails
FALLBACK_MODEL = "llama3.1:8b"

# Ollama configuration
OLLAMA_CONFIG = {
    "base_url": "http://localhost:11434",
    "timeout": 120,  # seconds
    "stream": True,  # Enable streaming for better UX
    "options": {
        "num_gpu": 99,  # Use all GPU layers
        "num_ctx": 8192,  # Context window
        "temperature": 0.7,
        "top_p": 0.9
    }
}

def get_model_info(model_id: str) -> dict:
    """Get model information by ID"""
    return LLM_MODELS.get(model_id, LLM_MODELS[DEFAULT_MODEL])

def get_recommended_models() -> list:
    """Get list of recommended models"""
    return [k for k, v in LLM_MODELS.items() if v.get("recommended")]

def get_all_models() -> list:
    """Get all available models"""
    return list(LLM_MODELS.keys())
