from dotenv import load_dotenv
import os
import joblib
import torch
from .DeepNN import DeepNN
import sys

load_dotenv(override = True)

APP_NAME = os.getenv('APP_NAME')
VERSION = os.getenv('VERSION')
SECRET_KEY_TOKEN = os.getenv('SECRET_KEY_TOKEN')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, 'models')

preprocessor = joblib.load(os.path.join(MODELS_DIR, 'preprocessor.pkl'))

deep_nn = torch.load(os.path.join(MODELS_DIR, 'deep_nn.pth'), weights_only=False)
    
