# DentAI – AI Powered Dental Diagnostic Assistant

DentAI is a complete, production-ready project scaffold designed to assist clinical workflows by identifying dental pathologies in dental X-ray scans. It is built as a modular application with a React SPA frontend and a FastAPI backend.

> [!NOTE]
> The actual YOLOv8 neural network inference is decoupled and ready for drop-in integration. The backend operates in a **Developer Demo Mode** returning clearly flagged mock predictions if the trained model file is not present.

---

## Technical Stack

### Frontend
- **Framework**: React (TypeScript + Vite)
- **Styling**: Tailwind CSS v4 (CSS-first configurations)
- **Routing**: React Router v6
- **Animations**: Framer Motion
- **Uploading**: React Dropzone
- **Icons**: React Icons
- **HTTP Client**: Axios

### Backend
- **Framework**: FastAPI (Python)
- **Image Processing**: OpenCV, NumPy, Pillow
- **Report Generation**: ReportLab (Generates hospital-standard clinical PDFs)
- **Data Persistence**: Local JSON files (`data/history.json`)

---

## Directory Structure

```
dentai/
├── backend/
│   ├── app/
│   │   ├── config.py             # Parses env vars, creates target folders
│   │   ├── main.py               # Main FastAPI entry point & CORS configuration
│   │   ├── models/
│   │   │   └── schemas.py        # Pydantic API response and request models
│   │   ├── routers/
│   │   │   ├── diagnostic.py     # Upload, Image, PDF serve, and model info endpoints
│   │   │   └── history.py        # History list, details, and delete endpoints
│   │   └── services/
│   │       ├── advice_engine.py  # Mapped definitions, causes, treatments, and urgencies
│   │       ├── health_score.py   # Deductive clinical scoring (0-100), risk/severity level
│   │       ├── history_service.py # Core local JSON database CRUD operations
│   │       ├── image_service.py  # OpenCV annotations & YOLOv8 drop-in hooks
│   │       └── report_service.py # ReportLab PDF report template engine
│   ├── data/                     # Local data workspace (Uploads, Predictions, PDFs)
│   ├── trained_models/           # Target folder for YOLOv8 weights best.pt
│   ├── .env.example              # Template backend env settings
│   ├── requirements.txt          # Python dependencies
│   └── run.py                    # Fast runner script (runs uvicorn on localhost:8000)
├── frontend/
│   ├── src/
│   │   ├── components/           # Navbar, Footer, Dropzones, Sliders, Score Cards, Gauges
│   │   ├── hooks/                # useDarkMode toggle state hooks
│   │   ├── layouts/              # Main Dashboard outline layouts
│   │   ├── pages/                # Home, About (System Spec), NotFound views
│   │   ├── services/             # Axios API calls mapping to backend
│   │   ├── types/                # TypeScript schemas for responses
│   │   ├── index.css             # Tailwind v4 theme CSS directives
│   │   ├── App.tsx               # Route declarations
│   │   └── main.tsx              # React mounting root
│   ├── index.html                # Google Font links & SEO headers
│   ├── tsconfig.json             # TypeScript compile options
│   └── vite.config.ts            # Vite bundle settings (Tailwind v4 loader)
└── .gitignore                    # Shared ignore patterns
```

---

## Getting Started

### 1. Set Up the Backend
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create a Python virtual environment and activate it:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the backend:
   ```bash
   python run.py
   ```
The API documentation will be available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

### 2. Set Up the Frontend
1. Navigate to the frontend directory:
   ```bash
   cd ../frontend
   ```
2. Install npm dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
The interface will open at [http://localhost:5173](http://localhost:5173).

---

## Integrating Your YOLOv8 Model

When you are ready to connect your trained dental pathology model:

1. **Deploy Model Weights**: Place your PyTorch weights file (named `best.pt`) inside the `backend/trained_models/` directory.
2. **Install Ultralytics**: Activate your backend virtual environment and run:
   ```bash
   pip install ultralytics
   ```
3. **Configure Image Service**: Open `backend/app/services/image_service.py` and locate the marked integration points:
   - **Load Model**: Uncomment the model loader lines under `# TODO: Load best.pt here`
   - **Run Inference**: Uncomment the YOLO inference lines under `# TODO: Run YOLO inference here`
   - **Convert Detections**: Map the YOLO prediction boxes and classification indexes into the frontend schema inside the `# TODO: Convert detections into frontend response schema` block.

The frontend dashboard will automatically detect the presence of the active model and update the status pill in the top header from "Demo Mode" to "YOLOv8 Active".
