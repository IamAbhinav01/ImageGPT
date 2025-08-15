import pytesseract
import requests
from PIL import Image
from pytesseract import Output
import cv2 as cv
import numpy as np


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def gray_scale(image):
    return cv.cvtColor(image,cv.COLOR_BGR2GRAY)


def remove_noise(image):
    return cv.medianBlur(image,3)


def thresholding(image):
    return cv.threshold(image,0,255,cv.THRESH_BINARY + cv.THRESH_OTSU)[1]


def get_text_from_image(image_path):
    """
    Extracts text from an image using Tesseract OCR.
    Args:
        image_path (str): Path to the image file.
    Returns:
        str: Extracted text from the image.
    """
    image = Image.open(image_path)
    new_size = (image.width * 2, image.height * 2)
    image = image.resize(new_size, Image.LANCZOS) 
    image.save("saved_image.png")
    config = r'-l eng --oem 3 --psm 6 -c preserve_interword_spaces=1'

    image = cv.imread("saved_image.png")
    image = gray_scale(image)
    image = remove_noise(image)
    image = thresholding(image)
    text =  pytesseract.image_to_string(image=image,lang='eng',config=config)
    return text
