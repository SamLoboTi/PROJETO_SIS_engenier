"""
Arquivo de configuração do projeto.
Centraliza variáveis de ambiente e constantes.
"""

import os
from pathlib import Path

# Diretórios
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
LOGS_DIR = DATA_DIR / "logs"

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./vendas.db")

# API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_DEBUG = os.getenv("API_DEBUG", "True").lower() == "true"

# Frontend
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = LOGS_DIR / "pipeline.log"

# Pipeline
PIPELINE_BATCH_SIZE = int(os.getenv("PIPELINE_BATCH_SIZE", 1000))
PIPELINE_VALIDATION_STRICT = os.getenv("PIPELINE_VALIDATION_STRICT", "False").lower() == "true"

# Previsão
FORECAST_DAYS = int(os.getenv("FORECAST_DAYS", 7))
FORECAST_MODEL = os.getenv("FORECAST_MODEL", "arima")




