export interface DiseaseDetection {
  id: string;
  disease_name: string;
  confidence: number;
  bounding_box: number[]; // [x1, y1, x2, y2]
  severity: 'Mild' | 'Moderate' | 'Severe';
  urgency: 'Low' | 'Routine' | 'Urgent' | 'Emergency';
  description: string;
  possible_causes: string;
  recommended_treatment: string;
  lifestyle_recommendations: string;
  preventive_care: string;
  tooth_number?: number;
  tooth_label?: string;
}

export interface AnalysisResponse {
  id: string;
  patient_name: string;
  original_image_url: string;
  annotated_image_url: string;
  detections: DiseaseDetection[];
  health_score: number;
  overall_risk_level: 'Low' | 'Moderate' | 'High';
  overall_severity: 'Mild' | 'Moderate' | 'Severe';
  created_at: string;
  is_demo: boolean;
  demo_warning?: string;
  patient_summary?: string;
  clinical_summary?: string;
}

export interface HistoryItem {
  id: string;
  patient_name: string;
  date: string;
  health_score: number;
  overall_risk_level: 'Low' | 'Moderate' | 'High';
  overall_severity: 'Mild' | 'Moderate' | 'Severe';
  detection_count: number;
  original_image_url: string;
  annotated_image_url: string;
}

export interface ModelInfoResponse {
  model_name: string;
  yolo_model_loaded: boolean;
  model_path: string;
  status: string;
  supported_diseases: string[];
}
