# src/detector.py
import cv2

class PersonDetector:
    def __init__(self):
        """Простой и быстрый детектор людей"""
        # Каскады для детекции людей
        self.body_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_fullbody.xml'
        )
        self.upper_body_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_upperbody.xml'
        )

    def detect(self, frame):
        """Быстрая детекция людей"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Детекция полного тела
        bodies = self.body_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=3,
            minSize=(50, 100)
        )
        
        # Если не нашли полное тело, ищем верхнюю часть
        if len(bodies) == 0:
            upper = self.upper_body_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=3,
                minSize=(40, 80)
            )
            return upper
        
        return bodies