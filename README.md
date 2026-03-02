Hapa nimekuandalia **README.md** ya kitaalamu na yenye maelezo sahihi kwa project yako ya **Rhea Soil Nutrient Prediction**, ikijumuisha setup, API, frontend na usage. Unaweza ku-copy & paste moja kwa moja:

---

```markdown
# Rhea Soil Nutrient Prediction

[![Python](https://img.shields.io/badge/python-3.10-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.95.2-green)](https://fastapi.tiangolo.com/)
[![LightGBM](https://img.shields.io/badge/LightGBM-3.3.5-orange)](https://lightgbm.readthedocs.io/)

Rhea Soil Nutrient Prediction ni project ya **machine learning** inayotabiri viashiria vya udongo (soil nutrients) kutoka data ya kijiografia na parameters zingine. Project hii inatumia **LightGBM regression model**, **scikit-learn preprocessing**, na **FastAPI** ku-expose API ambayo inafanya predictions moja kwa moja kutoka kwenye frontend HTML au bulk data.

---

## 📂 Structure ya Project

```

rhea_soil/
│
├── data/                  # Test data, sample submission
│   ├── TestSet.csv
│   ├── SampleSubmission.csv
│   └── TargetPred_To_Keep.csv
│
├── models/                # Trained model & preprocessing objects
│   ├── model.pkl
│   ├── scaler.pkl
│   └── train_features.pkl
│
├── src/                   # Backend source code
│   ├── api.py             # FastAPI server
│   ├── predict.py         # Bulk prediction script
│   ├── train.py           # Model training script
│   └── config.py          # Target column names
│
├── static/                # Frontend static files
│   ├── index.html
│   ├── app.js
│   └── style.css
│
├── venv/                  # Python virtual environment
└── README.md

````

---

## ⚡ Requirements

- Python 3.10+
- pandas
- numpy
- scikit-learn
- lightgbm
- fastapi
- uvicorn
- joblib

```bash
pip install -r requirements.txt
````

---

## 🏗️ Setup

1. Clone project:

```bash
git clone <your-repo-url>
cd rhea_soil
```

2. Activate virtual environment:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Train model (optional if models not included):

```bash
python src/train.py
```

5. Test bulk prediction script:

```bash
python src/predict.py
```

---

## 🚀 Run FastAPI Server

```bash
uvicorn src.api:app --reload
# run from the project root; src/app.py uses absolute paths internally
uvicorn src.app:app --reload --port 8000
```

* Server itafunguka kwenye `http://127.0.0.1:8000`
* Frontend HTML page ipo kwenye:
  `http://127.0.0.1:8000/static/index.html`

---

## 🔗 API Endpoints

| Endpoint       | Method | Description                                                   |
| -------------- | ------ | ------------------------------------------------------------- |
| `/api/status`  | GET    | Check if models are loaded and ready.                         |
| `/api/predict` | POST   | Run prediction for a single data point. JSON payload example: |

````json
{
  "latitude": -3.3869,
  "longitude": 36.682,
  "depth": 20,
  "date": "2026-03-02"
}
``` |
| `/api/submit`              | POST   | Run bulk prediction on `data/TestSet.csv` and save `submission.csv`. |

---

## 🧾 Frontend

- HTML, JS na CSS ziko kwenye `/static`  
- Form ya user input inatuma request `/api/predict`  
- Table ya result inarender majibu ya nutrients  
- Button ya **bulk prediction** inatuma request `/api/submit` na ku-save file

---

## 💡 Notes

- Model ina features ambazo zinatakiwa ziwepo kwenye test input. Missing features zinapewa default `0`.
- Dates zinatakiwa kuwa ISO format `YYYY-MM-DD` ili kuextract `year`, `month`, `day`.
- Bulk predictions zinatumia mask kutoka `TargetPred_To_Keep.csv`.

---

## 📄 License

MIT License – unaweza kutumia, kubadilisha na kusambaza bila restrictions.

---

## ✨ Authors

**Patrice S. Mgala** – Software Engineer & Project Developer – Tanzania

````

---

Ikiwa unataka, naweza pia kukuandalia **`requirements.txt` sahihi** na **example `config.py`** ili README iwe complete plug-and-play.

Unataka nifanye hilo pia?
