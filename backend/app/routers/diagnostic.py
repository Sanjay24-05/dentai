import os
import uuid
import shutil
from datetime import datetime
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Query
from fastapi.responses import FileResponse
from typing import Optional

from app.config import UPLOAD_DIR, PREDICTION_DIR, REPORT_DIR
from app.models.schemas import AnalysisResponse, ModelInfoResponse
from app.services.image_service import ImageService
from app.services.health_score import HealthScoringEngine
from app.services.history_service import HistoryService
from app.services.report_service import ReportService
from app.services.dicom_service import DicomService
from app.services.summary_service import SummaryService

router = APIRouter(prefix="/api/diagnostic", tags=["diagnostic"])

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_xray(
    file: UploadFile = File(...),
    patient_name: str = Form("Anonymous Patient")
):
    """
    Uploads a dental X-ray image (or DICOM) and runs diagnosis.
    Returns detected conditions, health score, and image download paths.
    """
    # Verify file is an image or DICOM
    content_type = file.content_type or ""
    filename_lower = (file.filename or "").lower()
    is_dcm_ext = filename_lower.endswith(('.dcm', '.dicom'))
    
    if not (content_type.startswith("image/") or content_type == "application/dicom" or is_dcm_ext):
        raise HTTPException(status_code=400, detail="Uploaded file must be a standard image (PNG/JPG) or a DICOM file (.dcm).")

    # Create unique analysis run ID
    run_id = f"run_{uuid.uuid4().hex[:12]}"
    file_ext = os.path.splitext(file.filename or "")[1] or ".png"
    original_filename = f"{run_id}{file_ext}"
    
    # Paths for files
    original_path = os.path.join(UPLOAD_DIR, original_filename)

    # Save uploaded file
    try:
        with open(original_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save uploaded image: {str(e)}")

    # Check if this is a DICOM file and process it
    analysis_image_path = original_path
    
    if DicomService.is_dicom_file(original_path):
        png_filename = f"converted_{run_id}.png"
        png_path = os.path.join(UPLOAD_DIR, png_filename)
        
        success, metadata, err_msg = DicomService.process_dicom(original_path, png_path)
        if not success:
            # Cleanup uploaded raw DICOM file
            if os.path.exists(original_path):
                os.remove(original_path)
            raise HTTPException(status_code=400, detail=f"Failed to process DICOM file: {err_msg}")
        
        # Auto-fill patient name from DICOM header if user provided the default "Anonymous Patient"
        if patient_name in ("Anonymous Patient", "") and metadata.get("patient_name"):
            patient_name = metadata["patient_name"]
            
        analysis_image_path = png_path
        original_filename = png_filename  # The web app should reference the displayable image

    # Perform analysis (includes YOLO integration points inside service)
    try:
        detections, annotated_path, is_demo = ImageService.analyze_image(analysis_image_path, patient_name)
    except Exception as e:
        # Cleanup uploaded file on failure
        if os.path.exists(original_path):
            os.remove(original_path)
        if analysis_image_path != original_path and os.path.exists(analysis_image_path):
            os.remove(analysis_image_path)
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

    # Calculate overall health scores
    health_score, risk_level, overall_severity = HealthScoringEngine.calculate_score(detections)

    # URLs for the frontend to fetch the images
    original_url = f"/api/diagnostic/images/uploads/{original_filename}"
    annotated_filename = os.path.basename(annotated_path)
    annotated_url = f"/api/diagnostic/images/predictions/{annotated_filename}"

    # Build the full diagnostic record
    analysis_record = {
        "id": run_id,
        "patient_name": patient_name,
        "original_image_url": original_url,
        "annotated_image_url": annotated_url,
        "original_image_path": original_path,
        "annotated_image_path": annotated_path,
        "detections": detections,
        "health_score": health_score,
        "overall_risk_level": risk_level,
        "overall_severity": overall_severity,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "is_demo": is_demo,
        "demo_warning": "YOLOv8 model is not integrated. Operating in developer demonstration mode." if is_demo else None
    }

    # Generate patient and clinical summaries using Gemini (or templates)
    try:
        pat_sum, clin_sum = SummaryService.generate_summaries(analysis_record)
        analysis_record["patient_summary"] = pat_sum
        analysis_record["clinical_summary"] = clin_sum
    except Exception as e:
        print(f"Failed to generate summaries: {e}")
        analysis_record["patient_summary"] = ""
        analysis_record["clinical_summary"] = ""

    # Generate PDF Report
    try:
        pdf_path = ReportService.generate_pdf(analysis_record)
        analysis_record["report_path"] = pdf_path
        analysis_record["report_url"] = f"/api/diagnostic/report/{run_id}"
    except Exception as e:
        # Logging report failure, but proceed to save history anyway
        print(f"Failed to generate report PDF: {e}")
        analysis_record["report_path"] = ""
        analysis_record["report_url"] = ""

    # Persist to local JSON history
    HistoryService.add_item(analysis_record)

    # Return response model
    return AnalysisResponse(**analysis_record)

@router.get("/model-info", response_model=ModelInfoResponse)
async def get_model_info():
    """
    Returns the status and configuration details of the backend YOLOv8 model.
    """
    loaded, message = ImageService.check_model_status()
    from app.services.advice_engine import AdviceEngine
    
    return ModelInfoResponse(
        yolo_model_loaded=loaded,
        model_path=str(ImageService.check_model_status()[1]),
        status=message,
        supported_diseases=AdviceEngine.get_supported_diseases()
    )

@router.get("/report/{run_id}")
async def get_pdf_report(run_id: str):
    """
    Downloads the generated hospital-style PDF report for a diagnostic.
    """
    record = HistoryService.get_by_id(run_id)
    if not record:
        raise HTTPException(status_code=404, detail="Diagnostic record not found.")

    pdf_path = record.get("report_path")
    if not pdf_path or not os.path.exists(pdf_path):
        # Regenerate report if it's missing but record exists
        try:
            pdf_path = ReportService.generate_pdf(record)
            record["report_path"] = pdf_path
            HistoryService.delete_item(run_id) # remove old
            HistoryService.add_item(record) # insert updated
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"PDF report file is missing and could not be generated: {str(e)}")

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename=f"DentAI_Report_{patient_cleaned(record.get('patient_name'))}_{run_id}.pdf"
    )

@router.get("/images/uploads/{filename}")
async def get_upload_image(filename: str):
    """Serve uploaded X-ray images."""
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Image not found.")
    return FileResponse(file_path)

@router.get("/images/predictions/{filename}")
async def get_prediction_image(filename: str):
    """Serve annotated prediction images."""
    file_path = os.path.join(PREDICTION_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Annotated image not found.")
    return FileResponse(file_path)

def patient_cleaned(name: str) -> str:
    """Helper to sanitize filename from patient name."""
    return "".join(c for c in name if c.isalnum() or c in ("-", "_")).rstrip()
