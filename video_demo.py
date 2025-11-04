import cv2
import time
from datetime import timedelta
from src.detector import PersonDetector
from src.utils import draw_detections, VideoWriter, ClipWriter

def main():
    import argparse
    
    ap = argparse.ArgumentParser()
    ap.add_argument("-i", "--input", required=True, help="Входное видео")
    ap.add_argument("-o", "--output", required=True, help="Выходное видео")
    ap.add_argument("--clip", action="store_true", help="Вырезать клипы с людьми")
    args = ap.parse_args()

    detector = PersonDetector()
    cap = cv2.VideoCapture(args.input)
    
    if not cap.isOpened():
        print(f"[ERROR] Не удалось открыть: {args.input}")
        return

    # Параметры видео
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    # Уменьшаем разрешение для скорости (если больше 720p)
    if width > 1280:
        scale = 1280 / width
        width = 1280
        height = int(height * scale)
    
    writer = VideoWriter(args.output, fps=fps, size=(width, height))
    clip_writer = ClipWriter(fps=fps) if args.clip else None
    
    print(f"[INFO] Обработка: {args.input}")
    print(f"[INFO] Разрешение: {width}x{height}, FPS: {fps}")
    print(f"[INFO] Кадров: {total_frames}")
    if args.clip:
        print("[INFO] Режим клипов включён")

    frame_idx = 0
    person_detected = False
    start_time = time.time()
    fps_display = 0.0

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Уменьшаем размер если нужно
            if width < cap.get(cv2.CAP_PROP_FRAME_WIDTH):
                frame = cv2.resize(frame, (width, height))

            # Детекция
            detections = detector.detect(frame)
            frame = draw_detections(frame, detections)
            
            # FPS
            elapsed = time.time() - start_time
            if elapsed > 0:
                fps_display = frame_idx / elapsed
            
            # Прогресс
            progress = (frame_idx / total_frames * 100) if total_frames > 0 else 0
            cv2.putText(frame, f"FPS: {fps_display:.1f} | {progress:.0f}% | People: {len(detections)}", 
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # Клипы
            if args.clip:
                current_time = timedelta(seconds=frame_idx / fps)
                has_person = len(detections) > 0
                
                if has_person and not person_detected:
                    clip_writer.start_clip(frame, current_time)
                elif not has_person and person_detected:
                    clip_writer.stop_clip(current_time)
                elif has_person:
                    clip_writer.write(frame)
                
                person_detected = has_person

            writer.write(frame)
            cv2.imshow("Processing", frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:
                print("\n[INFO] Остановка...")
                break
            
            if cv2.getWindowProperty("Processing", cv2.WND_PROP_VISIBLE) < 1:
                break

            frame_idx += 1
            
            # Прогресс в консоли
            if frame_idx % 30 == 0:
                eta = (total_frames - frame_idx) / fps_display if fps_display > 0 else 0
                print(f"\r[INFO] {frame_idx}/{total_frames} ({progress:.0f}%) | FPS: {fps_display:.1f} | ETA: {eta:.0f}s", end='')

    except KeyboardInterrupt:
        print("\n[INFO] Остановка...")
    finally:
        if args.clip and person_detected:
            clip_writer.stop_clip(timedelta(seconds=frame_idx / fps))

        total_time = time.time() - start_time
        print(f"\n[INFO] Готово! FPS: {frame_idx/total_time:.2f}")
        print(f"[INFO] Видео: {args.output}")
        if args.clip:
            print(f"[INFO] Клипы: results/clips/")

        cap.release()
        writer.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()