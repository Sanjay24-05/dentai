import os
import cv2
import numpy as np
from PIL import Image
from typing import List, Dict, Any, Tuple
from app.config import YOLO_MODEL_PATH, PREDICTION_DIR
from app.services.advice_engine import AdviceEngine
from app.services.tooth_mapper import ToothMapper


class ImageService:
    _yolo_model = None
    _model_loaded = False

    @classmethod
    def check_model_status(cls) -> Tuple[bool, str]:
        """
        Checks if the YOLO model file exists and ultralytics is installed.
        """
        model_exists = os.path.exists(YOLO_MODEL_PATH)
        if not model_exists:
            return False, f"Model file not found at {YOLO_MODEL_PATH}. Place your trained YOLOv8 'best.pt' file there."

        try:
            import ultralytics  # noqa: F401
            return True, f"YOLOv8 library and model file found at {YOLO_MODEL_PATH}. Ready to run."
        except ImportError:
            return False, "YOLOv8 model file found, but 'ultralytics' is not installed. Run: pip install ultralytics"

    @classmethod
    def load_model(cls):
        """
        Loads the YOLOv8 model from trained_models/best.pt into memory.
        The model is cached as a class variable so it is only loaded once.
        """
        if cls._model_loaded:
            return cls._yolo_model

        # =========================================================================
        # INTEGRATION POINT 1: Load best.pt here
        # =========================================================================
        try:
            from ultralytics import YOLO
            print(f"[DentAI] Loading YOLOv8 model from: {YOLO_MODEL_PATH}")
            cls._yolo_model = YOLO(str(YOLO_MODEL_PATH))
            cls._model_loaded = True
            print(f"[DentAI] YOLOv8 model loaded successfully. Classes: {list(cls._yolo_model.names.values())}")
        except Exception as e:
            print(f"[DentAI] Failed to load YOLO model: {e}")
            cls._yolo_model = None
            cls._model_loaded = False
        # =========================================================================

        return cls._yolo_model

    @classmethod
    def analyze_image(cls, image_path: str, patient_name: str) -> Tuple[List[Dict[str, Any]], str, bool]:
        """
        Runs YOLOv8 inference on the uploaded dental X-ray image.
        Falls back to clearly labelled demo mode if the model is not available.

        Returns:
            Tuple[detections_list, annotated_image_path, is_demo]
        """
        filename = os.path.basename(image_path)
        annotated_path = os.path.join(PREDICTION_DIR, f"annotated_{filename}")

        # Get image dimensions
        try:
            with Image.open(image_path) as img:
                width, height = img.size
        except Exception:
            width, height = 800, 600

        # Attempt to load model if not already loaded
        yolo_available, status_msg = cls.check_model_status()
        if yolo_available:
            cls.load_model()

        # =========================================================================
        # INTEGRATION POINT 2 & 3: Run YOLO inference + convert to frontend schema
        # =========================================================================
        if cls._model_loaded and cls._yolo_model is not None:
            try:
                print(f"[DentAI] Running YOLOv8 inference on: {image_path}")

                # ── Per-class confidence thresholds ───────────────────────────────
                # Fillings are radiographically ambiguous and the model over-fires
                # on them at low confidence. Each class has its own minimum bar;
                # anything below is silently discarded before reaching the UI.
                # Tune these values as you accumulate more labelled data.
                CLASS_CONF_THRESHOLDS: Dict[str, float] = {
                    # Filling: model is biased toward this class — require very high
                    # confidence before showing it; retrain with class weights to fix root cause
                    "Filling":            0.75,
                    "Dental Calculus":    0.45,
                    "Dental Caries":      0.35,
                    # High-stakes pathologies — keep low so we never miss them
                    "Periapical Abscess": 0.25,
                    "Periodontitis":      0.25,
                    "Gingivitis":         0.30,
                    "Impacted Tooth":     0.30,
                }
                DEFAULT_CONF_THRESHOLD = 0.30  # fallback for any unseen class

                # Cap how many detections of the same class are shown.
                # Prevents the model spamming "Filling x12" when the patient has 3.
                CLASS_MAX_DETECTIONS: Dict[str, int] = {
                    "Filling": 4,
                }
                DEFAULT_MAX_DETECTIONS = 6  # per class
                # ─────────────────────────────────────────────────────────────────

                # iou=0.35 → strict NMS: overlapping boxes on the same tooth get
                # collapsed into one instead of appearing as 4-5 stacked boxes.
                results = cls._yolo_model(image_path, conf=0.10, iou=0.35, verbose=False)

                detections: List[Dict[str, Any]] = []
                class_detection_counts: Dict[str, int] = {}  # tracks per-class count

                for r in results:
                    if r.boxes is None:
                        continue
                    for box in r.boxes:
                        # Extract coordinates, confidence, and class
                        x1, y1, x2, y2 = box.xyxy[0].tolist()
                        conf = float(box.conf[0])
                        class_id = int(box.cls[0])
                        class_name: str = cls._yolo_model.names[class_id]

                        # Gate 1: per-class confidence threshold
                        required_conf = CLASS_CONF_THRESHOLDS.get(class_name, DEFAULT_CONF_THRESHOLD)
                        if conf < required_conf:
                            print(f"[DentAI] Filtered '{class_name}' conf={conf:.2f} < {required_conf}")
                            continue

                        # Gate 2: per-class detection cap (already sorted by conf desc by YOLO)
                        current_count = class_detection_counts.get(class_name, 0)
                        max_allowed = CLASS_MAX_DETECTIONS.get(class_name, DEFAULT_MAX_DETECTIONS)
                        if current_count >= max_allowed:
                            print(f"[DentAI] Capped '{class_name}' at {max_allowed} detections")
                            continue
                        class_detection_counts[class_name] = current_count + 1

                        # Fetch clinical advice for this class
                        advice = AdviceEngine.get_advice(class_name)

                        # Map to FDI Tooth Numbering
                        cx = (x1 + x2) / 2.0
                        cy = (y1 + y2) / 2.0
                        norm_x = cx / width if width > 0 else 0.5
                        norm_y = cy / height if height > 0 else 0.5
                        tooth_number = ToothMapper.map_coordinates(norm_x, norm_y)
                        tooth_label = ToothMapper.get_tooth_label(tooth_number)

                        detections.append({
                            "id": f"det_{len(detections) + 1}",
                            "disease_name": class_name,
                            "confidence": conf,
                            "bounding_box": [x1, y1, x2, y2],
                            "severity": advice.get("default_severity", "Moderate"),
                            "urgency": advice.get("urgency", "Routine"),
                            "description": advice.get("description", ""),
                            "possible_causes": advice.get("possible_causes", ""),
                            "recommended_treatment": advice.get("recommended_treatment", ""),
                            "lifestyle_recommendations": advice.get("lifestyle_recommendations", ""),
                            "preventive_care": advice.get("preventive_care", ""),
                            "tooth_number": tooth_number,
                            "tooth_label": tooth_label
                        })

                print(f"[DentAI] Inference complete. {len(detections)} detection(s) passed per-class thresholds.")

                # Draw bounding boxes on the image using real detections
                cls._create_annotated_image(image_path, annotated_path, detections)

                return detections, annotated_path, False  # is_demo = False ✅

            except Exception as e:
                print(f"[DentAI] Inference error: {e}. Falling back to demo mode.")
                # Fall through to demo mode on unexpected inference failures
        # =========================================================================

        # ── DEMO / FALLBACK MODE ─────────────────────────────────────────────────
        # Reached only when the YOLO model is unavailable or inference fails.
        # All detections are clearly labelled [DEMO] so they are never mistaken
        # for real predictions.
        # ─────────────────────────────────────────────────────────────────────────
        is_demo = True

        try:
            with Image.open(image_path) as img:
                width, height = img.size
        except Exception:
            width, height = 800, 600

        demo_raw_detections = [
            {
                "disease_name": "Dental Caries [DEMO]",
                "confidence": 0.88,
                "bounding_box": [width * 0.25, height * 0.45, width * 0.35, height * 0.60],
                "severity": "Moderate",
            },
            {
                "disease_name": "Gingivitis [DEMO]",
                "confidence": 0.72,
                "bounding_box": [width * 0.10, height * 0.75, width * 0.50, height * 0.85],
                "severity": "Mild",
            },
            {
                "disease_name": "Periapical Abscess [DEMO]",
                "confidence": 0.91,
                "bounding_box": [width * 0.65, height * 0.55, width * 0.75, height * 0.72],
                "severity": "Severe",
            },
        ]

        detections = []
        for i, raw_det in enumerate(demo_raw_detections):
            base_name = raw_det["disease_name"].replace(" [DEMO]", "")
            advice = AdviceEngine.get_advice(base_name)
            
            # Map coordinates for demo
            bbox = raw_det["bounding_box"]
            cx = (bbox[0] + bbox[2]) / 2.0
            cy = (bbox[1] + bbox[3]) / 2.0
            norm_x = cx / width if width > 0 else 0.5
            norm_y = cy / height if height > 0 else 0.5
            tooth_number = ToothMapper.map_coordinates(norm_x, norm_y)
            tooth_label = ToothMapper.get_tooth_label(tooth_number)

            detections.append({
                "id": f"det_demo_{i + 1}",
                "disease_name": raw_det["disease_name"],
                "confidence": raw_det["confidence"],
                "bounding_box": raw_det["bounding_box"],
                "severity": raw_det["severity"],
                "urgency": advice.get("urgency", "Routine"),
                "description": advice.get("description", ""),
                "possible_causes": advice.get("possible_causes", ""),
                "recommended_treatment": advice.get("recommended_treatment", ""),
                "lifestyle_recommendations": advice.get("lifestyle_recommendations", ""),
                "preventive_care": advice.get("preventive_care", ""),
                "tooth_number": tooth_number,
                "tooth_label": tooth_label
            })

        cls._create_annotated_image(image_path, annotated_path, detections)
        return detections, annotated_path, is_demo

    @classmethod
    def _create_annotated_image(cls, src_path: str, dest_path: str, detections: List[Dict[str, Any]]):
        """
        Draws colour-coded bounding boxes and confidence labels on the image.
        Severity determines the box colour:
          Mild     → teal/blue  (BGR: 250, 190, 88)
          Moderate → amber      (BGR:  37, 150, 242)
          Severe   → red-coral  (BGR:  59,  59, 239)
        """
        img = cv2.imread(src_path)
        if img is None:
            img = np.zeros((600, 800, 3), dtype=np.uint8)

        color_map = {
            "Mild":     (250, 190, 88),
            "Moderate": (37, 150, 242),
            "Severe":   (59, 59, 239),
        }

        for det in detections:
            bbox     = det["bounding_box"]
            disease  = det["disease_name"]
            conf     = det["confidence"]
            severity = det["severity"]

            x1, y1, x2, y2 = [int(c) for c in bbox]
            color = color_map.get(severity, (0, 255, 0))

            # Bounding box
            cv2.rectangle(img, (x1, y1), (x2, y2), color, 3)

            # Label background + text
            label = f"{disease} ({conf:.0%})"
            (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(img, (x1, y1 - th - 10), (x1 + tw + 10, y1), color, -1)
            cv2.putText(img, label, (x1 + 5, y1 - 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2, cv2.LINE_AA)

        cv2.imwrite(dest_path, img)
