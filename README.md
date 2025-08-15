# ImageGPT 🖼️

ImageGPT is a powerful tool that combines OCR (Optical Character Recognition) with LLM capabilities to analyze images and provide intelligent responses to user queries about the image content.

## 🌟 Features

- **Image Text Extraction**: Automatically extracts text from uploaded images using OCR
- **Smart Analysis**: Processes image content using advanced LLM models
- **Clean Responses**: Provides well-structured, formatted responses without metadata
- **Flexible Integration**: Built with Python and modern web technologies
- **User-Friendly Interface**: Simple web interface for image uploads and queries

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip package manager
- Virtual environment (recommended)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/IamAbhinav01/ImageGPT.git
cd ImageGPT
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
Create a `.env` file in the project root and add:
```env
GROQ_API_KEY=your_api_key_here
```

### Usage

1. Start the application:
```bash
python main.py
```

2. Open your browser and navigate to `http://localhost:5000`
3. Upload an image and enter your query
4. Receive structured, clean responses about the image content

## 🛠️ Technical Details

### Components

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python, Flask
- **OCR**: Tesseract/EasyOCR
- **LLM Integration**: Groq API with Qwen model
- **Response Processing**: Custom regex patterns for clean output

### Key Files

- `main.py`: Application entry point and API routes
- `llm_image_connector.py`: Core logic for LLM integration
- `image_to_text.py`: OCR functionality
- `img_text_formatter.py`: Text processing utilities

## 📝 Example

Input:
```
Upload an image and ask: "What does this image contain?"
```

Output:
```
1. Image Description
   - Layout: [description of image layout]
   - Key Details: [important elements]

2. Analysis
   [Detailed breakdown of image contents]

3. Answer
   [Direct response to the query]
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Groq API for LLM capabilities
- Qwen model for accurate responses
- OCR libraries for text extraction

## 👤 Author

- **Abhinav** - [IamAbhinav01](https://github.com/IamAbhinav01)