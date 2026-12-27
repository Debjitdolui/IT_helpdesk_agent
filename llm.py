"""LLM configuration (temporarily using Gemini; swap to Bedrock later)."""

import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def get_llm() -> ChatGoogleGenerativeAI:
    """Create and return the configured Gemini chat model."""
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "Missing Gemini API key. Set GOOGLE_API_KEY (or GEMINI_API_KEY) in your .env file."
        )

    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0,
    )

# """LLM configuration using Amazon Bedrock."""
    

# from langchain_aws import ChatBedrockConverse
    
# load_dotenv()
    
    
# def get_llm() -> ChatBedrockConverse:
#     """Create and return the configured Amazon Bedrock chat model."""
#     model_id = os.getenv(
#         "BEDROCK_MODEL_ID",
#         "us.anthropic.claude-sonnet-4-20250514-v1:0",  # change to a model enabled in your region
#         )
#     region = os.getenv("AWS_REGION", os.getenv("AWS_DEFAULT_REGION", "us-east-1"))
    
#     return ChatBedrockConverse(
#             model=model_id,
#             region_name=region,
#             temperature=0,
#         )

