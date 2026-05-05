import cv2
from ultralytics import YOLO

# 1. Baza de date cu calorii (valori la 100g sau per bucata)
FOOD_DB = {
    "apple": {"calories": 52, "label_ro": "Mar"},
    "banana": {"calories": 89, "label_ro": "Banana"},
    "orange": {"calories": 47, "label_ro": "Portocala"},
    "broccoli": {"calories": 34, "label_ro": "Broccoli"},
    "carrot": {"calories": 41, "label_ro": "Morcov"},
    "pizza": {"calories": 266, "label_ro": "Pizza"},
    "donut": {"calories": 452, "label_ro": "Gogoasa"},
    "cake": {"calories": 257, "label_ro": "Tort/Prajitura"},
    "sandwich": {"calories": 250, "label_ro": "Sandwich"}
}

def load_model():
    return YOLO('yolov8n.pt')

def main():
    model = load_model()
    
    # Incerci indicii 0 sau 1 pana porneste camera
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

    while True:
        ret, frame = cap.read()
        if not ret: break

        results = model(frame, verbose=False)

        for r in results:
            for box in r.boxes:
                class_id = int(box.cls[0])
                label_en = model.names[class_id]
                
                # ANALIZA: Verificam daca obiectul detectat este in baza noastra de date
                if label_en in FOOD_DB:
                    food_info = FOOD_DB[label_en]
                    calorii = food_info["calories"]
                    nume_ro = food_info["label_ro"]

                    # Desenam caseta
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    
                    # Culoare: Verde pentru alimente sub 100 kcal, Rosu pentru cele peste
                    color = (0, 255, 0) if calorii < 100 else (0, 0, 255)
                    
                    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                    
                    # Afisam numele si caloriile
                    text = f"{nume_ro}: {calorii} kcal/100g"
                    cv2.putText(frame, text, (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

        cv2.imshow('Analiza Nutritionala AI', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()