from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from image_to_text import get_text_from_image
from img_text_formmatter import reformat_image_text
from dotenv import load_dotenv
import re

load_dotenv()

def prompt_image_connector(image_path: str, prompt_user: str) -> str:
    """
    Combines the user prompt and the uploaded image to generate a clean plain-text response.
    """
    # Step 1: Extract text from image
    raw_image_text = get_text_from_image(image_path)

    # Step 2: Reformat OCR text
    formatted_image_text = reformat_image_text(image_text=raw_image_text)

    # Step 3: Prepare messages
    messages = [
        SystemMessage(
            content=(
                "You are an AI assistant. "
                "Return a clear, structured, plain-text response based on the prompt and the image. "
                "Do NOT include any tags, JSON, or metadata. "
                "Include:\n"
                "1) Description of the image (layout, key details, objects, text).\n"
                "2) Explanation of how it relates to the prompt.\n"
                "3) Direct answer to the user query in readable text.\n"
                "Use bullet points and proper formatting. Avoid extra commentary."
            )
        ),
        HumanMessage(
            content=(
                f"User Prompt:\n{prompt_user}\n\n"
                f"Extracted Image Text:\n{formatted_image_text}"
            )
        ),
    ]

    # Step 4: Call the model directly
    model = ChatGroq(model="qwen/qwen3-32b", temperature=0)
    raw_response = model.invoke(messages)

    # Step 5: Extract clean content
    if hasattr(raw_response, 'content'):
        text_response = raw_response.content
    elif isinstance(raw_response, dict):
        text_response = raw_response.get('content', str(raw_response))
    else:
        text_response = str(raw_response)
        
    # Step 6: Clean the response
    # Remove internal thinking patterns
    text_response = re.sub(r"(?i)Okay,\s*let'?s\s+tackle\s+this\..*?(?=\n\n|\Z)", "", text_response)
    text_response = re.sub(r"(?i)First,\s+I\s+need\s+to.*?(?=\n\n|\Z)", "", text_response)
    text_response = re.sub(r"(?i)The\s+user'?s?\s+prompt\s+is.*?(?=\n\n|\Z)", "", text_response)
    text_response = re.sub(r"(?i)I\s+should.*?(?=\n\n|\Z)", "", text_response)
    
    # Remove any JSON/metadata patterns
    text_response = re.sub(r'{\s*"[^}]*}', "", text_response)
    text_response = re.sub(r"additional_kwargs=.*?(?=\n|\Z)", "", text_response)
    text_response = re.sub(r"response_metadata=.*?(?=\n|\Z)", "", text_response)
    text_response = re.sub(r"token_usage=.*?(?=\n|\Z)", "", text_response)
    
    # Clean up formatting
    text_response = re.sub(r"\s+\n", "\n", text_response)   # clean extra spaces before line breaks
    text_response = re.sub(r"\n{3,}", "\n\n", text_response)  # limit consecutive newlines
    text_response = text_response.strip()

    return text_response
