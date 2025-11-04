# 🚶 Real-Time Person Detector

<div align="center">

**Быстрая и простая детекция людей в реальном времени**

[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-blue.svg)](https://opencv.org/)
[![Python](https://img.shields.io/badge/Python-3.7+-green.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

*Веб-камера • Видеофайлы • 25+ FPS • Автоматическая нарезка клипов*

</div>

---

## ✨ Возможности

- 🎥 **Детекция в реальном времени** — обработка с веб-камеры на скорости 25-30 FPS
- 📹 **Обработка видео** — поддержка любых видеофайлов (MP4, AVI, и др.)
- ✂️ **Автонарезка клипов** — автоматическое сохранение фрагментов с людьми
- 📊 **Счётчик FPS** — отображение производительности в реальном времени
- ⚡ **Оптимизировано** — работает на CPU без GPU
- 🔧 **Простота использования** — готов к запуску из коробки

---

## 🚀 Быстрый старт

### Установка

```bash
# Клонировать репозиторий
git clone https://github.com/yourusername/Face_detector__real_time.git
cd Face_detector__real_time

# Установить зависимости
pip install -r requirements.txt
```

### Использование

#### 🎥 Веб-камера

```bash
python webcam_demo.py
```

Нажмите `q` или `ESC` для выхода.

#### 📹 Обработка видео

```bash
# Простая обработка
python video_demo.py -i input.mp4 -o output.mp4

# С автоматической нарезкой клипов
python video_demo.py -i input.mp4 -o output.mp4 --clip
```

Клипы сохраняются в `results/clips/`

---

## 📋 Требования

- Python 3.7+
- OpenCV 4.8+
- NumPy
- imutils

Полный список в [`requirements.txt`](requirements.txt)

---

## 🎯 Как это работает

Проект использует **Haar Cascade классификаторы** от OpenCV для детекции людей:

1. **Детектор** (`src/detector.py`) — использует каскады для поиска полного тела и верхней части тела
2. **Обработка** — каждый кадр анализируется в реальном времени
3. **Визуализация** — результаты отображаются с прямоугольниками и счётчиком FPS
4. **Запись** — опциональное сохранение обработанного видео и клипов

### Архитектура

```
Face_detector__real_time/
├── src/
│   ├── detector.py      # Класс PersonDetector
│   └── utils.py         # Рисование и запись видео
├── webcam_demo.py       # Демо с веб-камеры
├── video_demo.py        # Обработка видеофайлов
└── requirements.txt     # Зависимости
```

---

## 📊 Производительность

| Источник | Разрешение | FPS | Процессор |
|----------|-----------|-----|-----------|
| Веб-камера | 640x480 | 25-30 | Intel i5 |
| Видео 720p | 1280x720 | 20-25 | Intel i5 |
| Видео 1080p | 1920x1080 | 15-20 | Intel i5 |

*Без использования GPU, только CPU*

---

## 🛠️ Продвинутое использование

### Параметры video_demo.py

```bash
python video_demo.py -i INPUT -o OUTPUT [OPTIONS]

Опции:
  -i, --input      Входной видеофайл (обязательно)
  -o, --output     Выходной видеофайл (обязательно)
  --clip          Включить автонарезку клипов
```

### Структура выходных файлов

```
results/
├── output.mp4                    # Обработанное видео
└── clips/                        # Клипы с людьми (если --clip)
    ├── clip_00m05s_00m10s.mp4   # Клип с 5 по 10 секунду
    └── clip_00m23s_00m30s.mp4   # Клип с 23 по 30 секунду
```

---

## 🔧 Настройка детектора

Вы можете настроить параметры детектора в `src/detector.py`:

```python
# Детекция полного тела
bodies = self.body_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,    # Уменьшите для большей точности (медленнее)
    minNeighbors=3,     # Увеличьте для меньшего числа ложных срабатываний
    minSize=(50, 100)   # Минимальный размер человека в пикселях
)
```

---

## 📝 Примеры

### Обработка видео с веб-камеры

![Webcam Demo](https://via.placeholder.com/800x450/0d1117/58a6ff?text=Real-time+Person+Detection)

*Детекция людей с веб-камеры в реальном времени*

### Обработка видеофайла

![Video Demo](https://via.placeholder.com/800x450/0d1117/58a6ff?text=Video+Processing+Demo)

*Обработка и сохранение видео с детекцией*

---

## 🤝 Вклад в проект

Приветствуются любые улучшения! Процесс:

1. Fork репозитория
2. Создайте ветку (`git checkout -b feature/amazing-feature`)
3. Commit изменений (`git commit -m 'Add amazing feature'`)
4. Push в ветку (`git push origin feature/amazing-feature`)
5. Откройте Pull Request

---

## 📄 Лицензия

Распространяется под лицензией MIT. Подробности в [LICENSE](LICENSE).

---

## 🙏 Благодарности

- [OpenCV](https://opencv.org/) — библиотека компьютерного зрения
- [Haar Cascades](https://github.com/opencv/opencv/tree/master/data/haarcascades) — предобученные каскады

---

## 👤 Автор

**Иван**

- GitHub: [@x7nano](https://github.com/x7nano)
- Email: x7nano@gmail.com

---

<div align="center">

**⭐ Если проект вам понравился, поставьте звезду! ⭐**

Made with ❤️ and Python

</div>
