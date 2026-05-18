import os
from binance.client import Client
from bot.logging_config import get_logger

# =====================================================================
# API Configuration (Binance Futures Testnet USDT-M)
# =====================================================================
# Please generate your API key and secret from the Binance Futures Testnet
# website: https://testnet.binancefuture.com
# Replace the placeholders below with your credentials.
# =====================================================================
API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"

def get_futures_client(api_key=None, api_secret=None):
    """
    Initializes and returns a Binance API Client configured for the Futures Testnet.
    
    Order of precedence for API credentials:
    1. Direct arguments passed to this function.
    2. API_KEY / API_SECRET constants defined in this file.
    3. BINANCE_API_KEY / BINANCE_API_SECRET environment variables (including local .env file).
    """
    logger = get_logger()
    
    # Check and load local .env file automatically if it exists (pure Python helper)
    # The .env file should be located at the project root directory
    env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
    if os.path.exists(env_path):
        logger.debug("Discovered local .env file. Parsing environment variables...")
        try:
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    stripped = line.strip()
                    if stripped and not stripped.startswith("#") and "=" in stripped:
                        key, val = stripped.split("=", 1)
                        os.environ[key.strip()] = val.strip()
        except Exception as e:
            logger.warning(f"Could not read local .env file: {e}")
            
    # Fallback to local placeholders
    final_key = api_key or API_KEY
    final_secret = api_secret or API_SECRET
    
    # Check if they are still standard placeholders or empty
    is_key_placeholder = final_key in ("YOUR_TESTNET_API_KEY", "", None)
    is_secret_placeholder = final_secret in ("YOUR_TESTNET_API_SECRET", "", None)
    
    if is_key_placeholder or is_secret_placeholder:
        # Attempt to read from environment variables (which now includes loaded .env)
        env_key = os.environ.get("BINANCE_API_KEY")
        env_secret = os.environ.get("BINANCE_API_SECRET")
        
        if env_key:
            final_key = env_key
            is_key_placeholder = False
        if env_secret:
            final_secret = env_secret
            is_secret_placeholder = False

    # Throw descriptive validation exceptions if keys are missing
    if is_key_placeholder:
        logger.error("Binance Futures API Key has not been configured.")
        raise ValueError(
            "API Key is missing or is the default placeholder. Please update the API_KEY constant in "
            "bot/client.py, set the BINANCE_API_KEY environment variable, or supply it as an argument."
        )
        
    if is_secret_placeholder:
        logger.error("Binance Futures API Secret has not been configured.")
        raise ValueError(
            "API Secret is missing or is the default placeholder. Please update the API_SECRET constant in "
            "bot/client.py, set the BINANCE_API_SECRET environment variable, or supply it as an argument."
        )

    logger.debug("Initializing python-binance client with testnet credentials...")
    
    # Instantiate python-binance client with testnet=True flag
    client = Client(api_key=final_key, api_secret=final_secret, testnet=True)
    
    # Explicitly enforce the required Binance Futures Testnet REST base URL
    # Requirement: "Use base URL https://testnet.binancefuture.com"
    # Note: USDT-M Futures endpoint suffix is /fapi
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    
    logger.debug(f"Client successfully initialized. base_url={client.FUTURES_URL}")
    return client
