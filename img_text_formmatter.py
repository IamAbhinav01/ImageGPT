from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()


def reformat_image_text(image_text):
    """
    Reformats the extracted text from an image to a more structured format.
    Args:
        image_text (str): The text extracted from the image.
    Returns:
        str: Reformatted text.
    """
    prompt = [
    SystemMessage(
        content="You are a helpful assistant that reformats text extracted from images into a structured format. "
                "Your task is to take the text and reformat it into a more readable and structured form, "
                "removing any unnecessary characters or formatting, "
                "and also add words to make the text more readable and understandable."
    ),
    HumanMessage(content=image_text)
]

    model = ChatGroq(
        model="qwen/qwen3-32b",
        temperature=0.1,
    )
    output_parser = StrOutputParser()
    raw_response = model.invoke(prompt)
    return str(output_parser.parse(raw_response))