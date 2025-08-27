# Adaptive Traffic Signals Hackathon Starter

This project demonstrates an AI-powered adaptive traffic light system designed to reduce congestion in cities like Bangalore.  
It combines **YOLOv8-based vehicle detection**, **Reinforcement Learning (RL)** optimization, and **SUMO simulation** to create smarter intersections.

---

## 🚦 Features
- Real-time vehicle detection using YOLOv8
- Smart traffic signal optimization with RL
- SUMO traffic simulation integration
- Streamlit-based live dashboard
- Designed for hackathon-ready deployment

---

## ⚙️ Installation
```bash
git clone <YOUR_REPO_URL>
cd adaptive-traffic-signals
pip install -r requirements.txt
```

---

## ▶️ Run the System
```bash
# Run object detection
python detect.py

# Run optimization
python controller.py

# Launch dashboard
streamlit run dashboard.py
```

---

## 🧩 Hackathon Pitch Points
- Novel approach combining **AI + RL + Simulation**
- Real-world problem focus (Bangalore traffic)
- Can be deployed with **edge devices** (Raspberry Pi) & real-time camera feeds

---

## 📜 License
MIT License
