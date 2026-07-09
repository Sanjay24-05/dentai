import os
import json
from typing import Tuple, Dict, Any, List
from app.config import GEMINI_API_KEY

# Attempt to configure google-generativeai
GEMINI_AVAILABLE = False
if GEMINI_API_KEY:
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        GEMINI_AVAILABLE = True
        print("[DentAI] Gemini API successfully configured.")
    except Exception as e:
        print(f"[DentAI] Failed to configure Gemini API: {e}")


class SummaryService:
    @classmethod
    def generate_summaries(cls, record: Dict[str, Any]) -> Tuple[str, str]:
        """
        Generates a patient-friendly summary and a professional clinical summary.
        Uses the Gemini API if available, otherwise falls back to a deterministic template.

        Returns:
            Tuple[patient_summary, clinical_summary]
        """
        patient_name = record.get("patient_name", "Anonymous Patient")
        health_score = record.get("health_score", 100)
        risk_level = record.get("overall_risk_level", "Low")
        severity = record.get("overall_severity", "Mild")
        detections: List[Dict[str, Any]] = record.get("detections", [])

        # If Gemini is configured and there are detections, attempt to query the API
        if GEMINI_AVAILABLE and detections:
            try:
                # Prepare a structured prompt with detections details
                detections_summary = []
                for det in detections:
                    detections_summary.append(
                        f"- Condition: {det.get('disease_name')} "
                        f"on {det.get('tooth_label', 'general cavity')} "
                        f"(Severity: {det.get('severity')}, Urgency: {det.get('urgency')})"
                    )
                detections_str = "\n".join(detections_summary)

                prompt = f"""
                You are a professional dental AI assistant. Analyze the following dental diagnostic findings and generate a JSON response.
                
                Patient Name: {patient_name}
                Oral Health Score: {health_score}/100
                Overall Risk Level: {risk_level}
                Highest Pathology Severity: {severity}
                
                Pathology Detections:
                {detections_str}
                
                Generate a JSON object containing exactly two keys:
                1. "patient_summary": A warm, encouraging, and clear explanation of the findings in lay terms. Reassure the patient, explain what the detections mean, suggest specific daily hygiene actions (like brushing/flossing specific areas), and state when they should see a dentist. Keep it to 3-4 sentences.
                2. "clinical_summary": A formal, concise clinical note written in standard dental charting terminology for a dentist. List the specific teeth and quadrants affected, note any urgent priorities (like abscesses), and outline professional follow-up recommendations. Keep it to 3-4 sentences.

                Return ONLY a valid JSON block. Do not include markdown code block formatting (like ```json), introduction, or explanations outside the JSON.
                """

                model = genai.GenerativeModel('gemini-2.5-flash')
                response = model.generate_content(prompt)
                
                # Clean JSON formatting wrappers if model included them
                text_response = response.text.strip()
                if text_response.startswith("```json"):
                    text_response = text_response[7:]
                if text_response.endswith("```"):
                    text_response = text_response[:-3]
                text_response = text_response.strip()

                data = json.loads(text_response)
                patient_sum = data.get("patient_summary", "")
                clinical_sum = data.get("clinical_summary", "")

                if patient_sum and clinical_sum:
                    return patient_sum, clinical_sum

            except Exception as e:
                print(f"[DentAI] Gemini summary generation error: {e}. Falling back to templates.")

        # Fallback to local template generator
        return cls._generate_template_summaries(patient_name, health_score, risk_level, detections)

    @classmethod
    def _generate_template_summaries(
        cls, 
        patient_name: str, 
        health_score: int, 
        risk_level: str, 
        detections: List[Dict[str, Any]]
    ) -> Tuple[str, str]:
        """
        Deterministic fallback template generator when Gemini API is unavailable or fails.
        """
        if not detections:
            pat_sum = (
                f"Hello {patient_name}! Your scan is clear and we did not detect any active pathologies. "
                "Your oral health score is a perfect 100/100. Keep up the excellent work with brushing and flossing twice daily, "
                "and schedule your standard 6-month checkup."
            )
            clin_sum = (
                f"Diagnostic screening completed for patient {patient_name}. "
                "No radiological indicators of caries, gingivitis, or abscesses detected. "
                "Patient exhibits low risk. Advise standard preventative cleanings."
            )
            return pat_sum, clin_sum

        # Count conditions
        caries_count = sum(1 for d in detections if "caries" in d.get("disease_name", "").lower())
        abscess_count = sum(1 for d in detections if "abscess" in d.get("disease_name", "").lower())
        others_count = len(detections) - caries_count - abscess_count

        # Formulate patient message
        pat_parts = []
        if caries_count > 0:
            pat_parts.append(f"{caries_count} cavity location(s)")
        if abscess_count > 0:
            pat_parts.append(f"{abscess_count} potential deep infection(s) requiring immediate attention")
        if others_count > 0:
            pat_parts.append(f"{others_count} other condition(s) (like gum inflammation or tartar accumulation)")

        pat_sum = (
            f"Hello {patient_name}. Our AI assistant analyzed your dental scan and identified: {', '.join(pat_parts)}. "
            f"Your current oral health score is {health_score}/100, placing you at a {risk_level} risk level. "
            "We highly recommend booking an appointment with your dentist soon. Focus on thorough flossing and brushing around the affected regions."
        )

        # Formulate clinical message
        clin_findings = []
        for det in detections:
            t_num = det.get("tooth_number")
            t_suffix = f" on Tooth {t_num}" if t_num else " (general area)"
            clin_findings.append(f"{det.get('disease_name')}{t_suffix} [Severity: {det.get('severity')}]")

        clin_sum = (
            f"Clinical screening for patient {patient_name} reveals {len(detections)} pathology indicator(s). "
            f"Oral Health Score: {health_score}/100 (Risk: {risk_level}). Findings: {'; '.join(clin_findings)}. "
            "Advise immediate clinical evaluation for high-severity locations and standard restorative therapies."
        )

        return pat_sum, clin_sum
