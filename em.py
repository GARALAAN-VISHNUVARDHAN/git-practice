import pygame
import cv2
from ultralytics import YOLO
import threading

# ------------------------ Pygame Setup ------------------------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Traffic Management with Emergency Detection")

# Colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

# Font
font = pygame.font.SysFont(None, 40)

# Traffic signal state
signal = "RED"
signal_timer = 0
signal_duration = {"RED": 5, "GREEN": 5, "YELLOW": 2}

# Emergency vehicle flag
emergency_active = False

# ------------------------ YOLO Setup ------------------------
model = YOLO("yolov8n.pt")  # small YOLOv8 model for real-time detection
cap = cv2.VideoCapture(0)

def detect_emergency():
    """Detect emergency vehicle from camera frames."""
    global emergency_active
    while True:
        ret, frame = cap.read()
        if not ret:
            continue
        results = model(frame, conf=0.4)  # confidence threshold
        emergency_active = False  # reset
        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls].lower()
                # Emergency vehicles
                if label in ["ambulance", "fire truck", "police car", "truck"]:
                    emergency_active = True
                    break
            if emergency_active:
                break

# Start YOLO detection in a separate thread
threading.Thread(target=detect_emergency, daemon=True).start()

# ------------------------ Main Loop ------------------------
clock = pygame.time.Clock()
running = True

while running:
    screen.fill(WHITE)
    
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ------------------ Traffic Signal Logic ------------------
    if emergency_active:
        current_signal = "GREEN"
    else:
        signal_timer += clock.get_time() / 1000  # convert to seconds
        if signal == "RED" and signal_timer > signal_duration["RED"]:
            signal = "GREEN"
            signal_timer = 0
        elif signal == "GREEN" and signal_timer > signal_duration["GREEN"]:
            signal = "YELLOW"
            signal_timer = 0
        elif signal == "YELLOW" and signal_timer > signal_duration["YELLOW"]:
            signal = "RED"
            signal_timer = 0
        current_signal = signal

    # ------------------ Draw Traffic Light ------------------
    pygame.draw.rect(screen, (50, 50, 50), (WIDTH-150, 50, 100, 300))  # traffic light box
    pygame.draw.circle(screen, RED if current_signal=="RED" else (100,0,0), (WIDTH-100, 100), 30)
    pygame.draw.circle(screen, YELLOW if current_signal=="YELLOW" else (100,100,0), (WIDTH-100, 200), 30)
    pygame.draw.circle(screen, GREEN if current_signal=="GREEN" else (0,100,0), (WIDTH-100, 300), 30)

    # ------------------ Display Emergency Message ------------------
    if emergency_active:
        text = font.render("EMERGENCY VEHICLE DETECTED!", True, RED)
        screen.blit(text, (100, 500))
    
    pygame.display.update()
    clock.tick(30)

# ------------------------ Cleanup ------------------------
cap.release()
pygame.quit()
