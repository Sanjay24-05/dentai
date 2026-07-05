from typing import List, Dict, Any, Tuple

class HealthScoringEngine:
    SEVERITY_DEDUCTIONS = {
        "Mild": 8,
        "Moderate": 15,
        "Severe": 25
    }

    @classmethod
    def calculate_score(cls, detections: List[Dict[str, Any]]) -> Tuple[int, str, str]:
        """
        Calculates oral health score, risk level, and overall severity.
        Detections are expected to have 'severity' and 'confidence' fields.
        Returns:
            Tuple[health_score, risk_level, overall_severity]
        """
        if not detections:
            return 100, "Low", "Mild"

        score = 100.0
        max_severity_val = 0  # 0: None, 1: Mild, 2: Moderate, 3: Severe
        severity_mapping = {"Mild": 1, "Moderate": 2, "Severe": 3}

        # Deduct based on detections
        for det in detections:
            severity = det.get("severity", "Moderate")
            confidence = det.get("confidence", 1.0)
            
            # Base deduction
            base_deduction = cls.SEVERITY_DEDUCTIONS.get(severity, 15)
            
            # Apply deduction adjusted for confidence (e.g. if we are 90% sure, deduct 90% of the penalty)
            deduction = base_deduction * confidence
            score -= deduction

            # Track highest severity
            sev_val = severity_mapping.get(severity, 2)
            if sev_val > max_severity_val:
                max_severity_val = sev_val

        # Clamp score between 0 and 100
        health_score = max(0, min(100, int(round(score))))

        # Determine overall risk level
        if health_score >= 80:
            risk_level = "Low"
        elif health_score >= 50:
            risk_level = "Moderate"
        else:
            risk_level = "High"

        # Determine overall severity string
        rev_severity_mapping = {1: "Mild", 2: "Moderate", 3: "Severe"}
        overall_severity = rev_severity_mapping.get(max_severity_val, "Mild")

        return health_score, risk_level, overall_severity
