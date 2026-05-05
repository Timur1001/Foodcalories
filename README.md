# Foodcalories
🍎 AI Food & Calorie Tracker
Acesta este un proiect de Inteligență Artificială creat pentru a recunoaște diferite tipuri de mâncare prin camera web și pentru a afișa automat numărul de calorii. Proiectul folosește modelul YOLOv8 antrenat pe Kaggle.

🚀 Funcționalități
Detecție în timp real: Recunoaște alimentele folosind camera video a calculatorului.

Analiză Nutrițională: Afișează caloriile pentru fiecare aliment detectat (ex: mere, banane, pizza).

Interfață Vizuală: Marchează alimentele cu pătrate verzi (sănătoase) sau roșii (bogate în calorii).

🛠️ Tehnologii Folosite
Python: Limbajul de programare principal.

OpenCV: Pentru accesarea camerei web și procesarea imaginilor.

YOLOv8 (Ultralytics): Modelul de Deep Learning pentru recunoașterea obiectelor.

Conda: Pentru gestionarea mediului de lucru virtual.

Kaggle: Platforma folosită pentru antrenarea "creierului" AI pe seturi mari de date.

📦 Instalare și Rulare
Clonează acest folder pe Desktop.

Deschide Anaconda Prompt și creează mediul:

Bash
conda activate food_ai
Instalează librăriile necesare:

Bash
pip install ultralytics opencv-python
Rulează aplicația:

Bash
python food_project.py
🧠 Cum a fost antrenat?
Modelul a fost antrenat folosind un dataset de tip Fruit and Vegetable Detection de pe Kaggle. Am folosit un accelerator GPU T4 pentru a învăța AI-ul să identifice formele și culorile specifice mâncărurilor, generând fișierul best.pt.
