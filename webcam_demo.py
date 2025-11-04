import cv2
import time
from src.detector import PersonDetector
from src.utils import draw_detections

def main():
    detector = PersonDetector()
    cap = cv2.VideoCapture(0)
    
    # Устанавливаем разрешение для скорости
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    if not cap.isOpened():
        print("[ERROR] Не удалось открыть веб-камеру")
        return
    
    print("[INFO] Запуск детектора людей (реальное время)")
    print("[INFO] Нажмите 'q' или ESC для выхода")
    
    fps_start = time.time()
    fps_count = 0
    fps_display = 0.0

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Детекция людей
            detections = detector.detect(frame)
            frame = draw_detections(frame, detections)

            # Подсчет FPS
            fps_count += 1
            if time.time() - fps_start > 1.0:
                fps_display = fps_count / (time.time() - fps_start)
                fps_count = 0
                fps_start = time.time()

            # Отображаем информацию
            cv2.putText(frame, f"FPS: {fps_display:.1f} | People: {len(detections)}", 
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, "Press 'q' or ESC to exit", 
                        (10, frame.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            cv2.imshow("Person Detection", frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:
                break
            
            if cv2.getWindowProperty("Person Detection", cv2.WND_PROP_VISIBLE) < 1:
                break
                
    except KeyboardInterrupt:
        print("\n[INFO] Остановка...")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print(f"[INFO] FPS: {fps_display:.2f}")

if __name__ == "__main__":
    main()