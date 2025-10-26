import pandas as pd 
from .Patient import Patient
import torch
import torch.nn as nn
import sys
from .DeepNN import DeepNN

sys.modules['__main__'].DeepNN = DeepNN

def predict_new(data:Patient , preprocessor, model):
    df = pd.DataFrame([data.model_dump()])
    X_preprocessed = preprocessor.transform(df)
    X_new = torch.FloatTensor(X_preprocessed)
    y_prob = 0
    if isinstance(model, nn.Module):
        model.eval()
        with torch.no_grad():
            y_prob_tensor = model(X_new)
            y_prob = float(y_prob_tensor.item())
            y_det = bool(y_prob >= 0.5)
            if(not y_det):
                y_prob = 1 - y_prob 

    return {
        "stroke-detection" : y_det,
        "Accuracy": f'{y_prob:0.4f}'

    }


