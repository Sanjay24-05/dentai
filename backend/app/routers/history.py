from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.schemas import HistoryItem, AnalysisResponse
from app.services.history_service import HistoryService

router = APIRouter(prefix="/api/diagnostic", tags=["history"])

@router.get("/history", response_model=List[HistoryItem])
async def get_history():
    """
    Returns a list of all historical dental analyses.
    """
    history_records = HistoryService.get_all()
    
    # Map raw history records into HistoryItem schema
    summary_items = []
    for record in history_records:
        summary_items.append(
            HistoryItem(
                id=record.get("id"),
                patient_name=record.get("patient_name"),
                date=record.get("created_at"),
                health_score=record.get("health_score"),
                overall_risk_level=record.get("overall_risk_level"),
                overall_severity=record.get("overall_severity"),
                detection_count=len(record.get("detections", [])),
                original_image_url=record.get("original_image_url"),
                annotated_image_url=record.get("annotated_image_url")
            )
        )
    return summary_items

@router.get("/history/{run_id}", response_model=AnalysisResponse)
async def get_history_detail(run_id: str):
    """
    Returns the detailed results for a specific past analysis.
    """
    record = HistoryService.get_by_id(run_id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Diagnostic record with ID '{run_id}' not found."
        )
    
    return AnalysisResponse(**record)

@router.delete("/history/{run_id}")
async def delete_history_item(run_id: str):
    """
    Deletes a historical analysis record.
    """
    success = HistoryService.delete_item(run_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Diagnostic record with ID '{run_id}' not found or could not be deleted."
        )
    return {"status": "success", "message": f"Record {run_id} successfully deleted."}
