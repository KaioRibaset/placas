import cv2
import numpy as np
from tensorflow.keras.models import load_model
from ultralytics import YOLO
import os

# Caminhos absolutos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
modelo_yolo = YOLO(os.path.join(BASE_DIR, "best.pt"))
modelo_keras = load_model(os.path.join(BASE_DIR, "modelo.h5"))

def processar_imagem(caminho):
    img = cv2.imread(caminho)
    if img is None:
        return "Erro", 0.0

    # YOLO detections (opcional)
    results = modelo_yolo(img)[0]
    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cv2.rectangle(img, (x1, y1), (x2, y2), (255,0,0), 2)

    # Pré-processamento para Keras
    img_resized = cv2.resize(img, (32, 32))
    gray = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    gray = gray / 255.0
    gray = gray.reshape(1, 32, 32, 1)

    pred = modelo_keras.predict(gray)
    classe = int(np.argmax(pred))
    confianca = float(np.max(pred))

    return f"Classe {classe}", confianca
