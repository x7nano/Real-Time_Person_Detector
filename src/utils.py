# src/utils.py
import cv2
import os
from datetime import timedelta

def draw_detections(frame, detections, color=(0, 255, 0), thickness=2):
    """Рисует прямоугольники вокруг людей"""
    for (x, y, w, h) in detections:
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, thickness)
        cv2.putText(frame, 'Person', (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return frame

class VideoWriter:
    def __init__(self, output_path, fps=30.0, size=(640, 480)):
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        self.writer = cv2.VideoWriter(output_path, fourcc, fps, size)
    
    def write(self, frame):
        self.writer.write(frame)
    
    def release(self):
        self.writer.release()

class ClipWriter:
    def __init__(self, output_dir="results/clips", min_duration=1.0, fps=30.0):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        self.min_duration = min_duration
        self.fps = fps
        self.writer = None
        self.start_time = None
        self.frame_count = 0
        self.current_path = None

    def start_clip(self, frame, timestamp):
        if self.writer is not None:
            return

        size = (frame.shape[1], frame.shape[0])
        filename = f"clip_{self._format_time(timestamp)}.mp4"
        self.current_path = os.path.join(self.output_dir, filename)

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        self.writer = cv2.VideoWriter(self.current_path, fourcc, self.fps, size)
        self.start_time = timestamp
        self.frame_count = 0
        print(f"[CLIP] Запись: {filename}")

    def write(self, frame):
        if self.writer is not None:
            self.writer.write(frame)
            self.frame_count += 1

    def stop_clip(self, end_timestamp):
        if self.writer is None:
            return

        duration = self.frame_count / self.fps
        self.writer.release()
        self.writer = None

        if duration >= self.min_duration:
            final_name = f"clip_{self._format_time(self.start_time)}_{self._format_time(end_timestamp)}.mp4"
            final_path = os.path.join(self.output_dir, final_name)
            
            if os.path.exists(self.current_path):
                os.rename(self.current_path, final_path)
                print(f"[CLIP] Сохранён: {final_name} ({duration:.1f}s)")
        else:
            if os.path.exists(self.current_path):
                os.remove(self.current_path)
            print(f"[CLIP] Удалён (короткий: {duration:.1f}s)")

        self.current_path = None

    def _format_time(self, td):
        total_sec = int(td.total_seconds())
        m = total_sec // 60
        s = total_sec % 60
        return f"{m:02d}m{s:02d}s"