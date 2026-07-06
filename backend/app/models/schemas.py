from pydantic import BaseModel, Field
from typing import List, Optional

class DiseaseDetection(BaseModel):
    id: str = Field(..., description="Unique detection ID")
    disease_name: str = Field(..., description="Name of the detected dental disease")
    confidence: float = Field(..., description="Confidence score from 0.0 to 1.0")
    bounding_box: List[float] = Field(..., description="Bounding box coordinates [x1, y1, x2, y2]")
    severity: str = Field(..., description="Severity of the detected condition: Mild, Moderate, Severe")
    urgency: str = Field(..., description="Urgency of treatment: Low, Routine, Urgent, Emergency")
    description: str = Field(..., description="Brief description of the disease")
    possible_causes: str = Field(..., description="Common causes of the disease")
    recommended_treatment: str = Field(..., description="Recommended medical treatment")
    lifestyle_recommendations: str = Field(..., description="Lifestyle recommendations for patient care")
    preventive_care: str = Field(..., description="Preventive habits to avoid recurrence")
    tooth_number: Optional[int] = Field(default=None, description="Tooth number in FDI notation")
    tooth_label: Optional[str] = Field(default=None, description="Description of the mapped tooth")

class AnalysisResponse(BaseModel):
    id: str = Field(..., description="Unique diagnostic run ID")
    patient_name: str = Field(..., description="Name of the patient")
    original_image_url: str = Field(..., description="URL to access the original uploaded image")
    annotated_image_url: str = Field(..., description="URL to access the annotated image with overlays")
    detections: List[DiseaseDetection] = Field(default=[], description="List of detected dental conditions")
    health_score: int = Field(..., ge=0, le=100, description="Overall oral health score from 0 to 100")
    overall_risk_level: str = Field(..., description="Overall risk level: Low, Moderate, High")
    overall_severity: str = Field(..., description="Overall severity: Mild, Moderate, Severe")
    created_at: str = Field(..., description="Timestamp of when the analysis was performed")
    is_demo: bool = Field(default=False, description="Flag indicating if mockup predictions were used because YOLO model is not loaded")
    demo_warning: Optional[str] = Field(default=None, description="Warning explanation if using demo prediction")
    patient_summary: Optional[str] = Field(default=None, description="Patient-friendly analysis summary")
    clinical_summary: Optional[str] = Field(default=None, description="Clinician professional summary")

class HistoryItem(BaseModel):
    id: str
    patient_name: str
    date: str
    health_score: int
    overall_risk_level: str
    overall_severity: str
    detection_count: int
    original_image_url: str
    annotated_image_url: str

class ModelInfoResponse(BaseModel):
    model_name: str = "DentAI YOLOv8 Dental Diagnostician"
    yolo_model_loaded: bool = False
    model_path: str
    status: str
    supported_diseases: List[str]
