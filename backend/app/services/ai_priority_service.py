"""
AI Priority Scoring Service
Menghitung priority score untuk disaster berdasarkan multiple factors
Algorithm: Weighted scoring dengan normalization
"""
from datetime import datetime, timezone
from typing import Dict, Tuple
from sqlalchemy.orm import Session
from app.models.disaster import Disaster, SeverityLevel

class PriorityScorer:
    """
    AI Priority Scoring Algorithm
    
    Formula:
    Priority Score = (Severity * 0.4) + (Impact * 0.3) + (Urgency * 0.3)
    
    Components:
    1. Severity Score (0-100): Berdasarkan severity level disaster
    2. Impact Score (0-100): Berdasarkan affected_people, casualties, damaged_buildings
    3. Urgency Score (0-100): Berdasarkan waktu kejadian (semakin baru = semakin urgent)
    
    Output: Priority score 0-100 (100 = highest priority)
    """
    
    # Weights untuk scoring components
    WEIGHT_SEVERITY = 0.4
    WEIGHT_IMPACT = 0.3
    WEIGHT_URGENCY = 0.3
    
    # Severity level mapping ke score
    SEVERITY_SCORES = {
        SeverityLevel.RINGAN: 25,
        SeverityLevel.SEDANG: 50,
        SeverityLevel.BERAT: 75,
        SeverityLevel.SANGAT_BERAT: 100,
    }
    
    @staticmethod
    def calculate_severity_score(severity: SeverityLevel) -> float:
        """
        Calculate severity score (0-100)
        Input: SeverityLevel enum
        Output: Score berdasarkan mapping
        """
        return float(PriorityScorer.SEVERITY_SCORES.get(severity, 0))
    
    @staticmethod
    def calculate_impact_score(
        affected_people: int,
        casualties: int,
        damaged_buildings: int
    ) -> float:
        """
        Calculate impact score (0-100) berdasarkan dampak disaster
        
        Formula:
        - affected_people: normalized (0-1000+ people = 0-40 score)
        - casualties: normalized (0-100+ casualties = 0-40 score)
        - damaged_buildings: normalized (0-200+ buildings = 0-20 score)
        
        Total max: 100
        """
        # Normalize affected_people (max 1000 = full score)
        people_score = min((affected_people / 1000.0) * 40, 40)
        
        # Normalize casualties (max 100 = full score, weighted higher)
        casualties_score = min((casualties / 100.0) * 40, 40)
        
        # Normalize damaged_buildings (max 200 = full score)
        buildings_score = min((damaged_buildings / 200.0) * 20, 20)
        
        total_score = people_score + casualties_score + buildings_score
        return min(total_score, 100.0)
    
    @staticmethod
    def calculate_urgency_score(occurred_at: datetime) -> float:
        """
        Calculate urgency score (0-100) berdasarkan waktu kejadian
        Semakin baru = semakin urgent
        
        Formula:
        - 0-24 jam: 100 score (sangat urgent)
        - 1-3 hari: 80-100 score (urgent)
        - 3-7 hari: 60-80 score (perlu perhatian)
        - 7-14 hari: 40-60 score (prioritas sedang)
        - 14+ hari: 0-40 score (prioritas rendah)
        """
        now = datetime.now(timezone.utc)
        
        # Handle timezone-naive datetime
        if occurred_at.tzinfo is None:
            occurred_at = occurred_at.replace(tzinfo=timezone.utc)
        
        time_diff = now - occurred_at
        hours_passed = time_diff.total_seconds() / 3600
        
        if hours_passed < 0:
            # Future datetime = set to max urgency
            return 100.0
        elif hours_passed <= 24:
            # 0-24 jam = 100
            return 100.0
        elif hours_passed <= 72:
            # 1-3 hari = linear decay 100 -> 80
            return 100 - ((hours_passed - 24) / 48) * 20
        elif hours_passed <= 168:
            # 3-7 hari = linear decay 80 -> 60
            return 80 - ((hours_passed - 72) / 96) * 20
        elif hours_passed <= 336:
            # 7-14 hari = linear decay 60 -> 40
            return 60 - ((hours_passed - 168) / 168) * 20
        else:
            # 14+ hari = exponential decay 40 -> 0
            days_passed = hours_passed / 24
            decay_factor = max(0, 1 - ((days_passed - 14) / 30))
            return 40 * decay_factor
    
    @classmethod
    def calculate_priority(cls, disaster: Disaster) -> Tuple[float, Dict[str, float]]:
        """
        Calculate overall priority score untuk disaster
        
        Returns:
            Tuple[float, Dict]: (priority_score, breakdown_scores)
            - priority_score: Final weighted score (0-100)
            - breakdown_scores: Dict dengan detail per component
        """
        # Calculate each component
        severity_score = cls.calculate_severity_score(disaster.severity)
        impact_score = cls.calculate_impact_score(
            disaster.affected_people,
            disaster.casualties,
            disaster.damaged_buildings
        )
        urgency_score = cls.calculate_urgency_score(disaster.occurred_at)
        
        # Calculate weighted total
        priority_score = (
            (severity_score * cls.WEIGHT_SEVERITY) +
            (impact_score * cls.WEIGHT_IMPACT) +
            (urgency_score * cls.WEIGHT_URGENCY)
        )
        
        # Round to 2 decimal places
        priority_score = round(priority_score, 2)
        
        # Breakdown untuk debugging/explanation
        breakdown = {
            "severity_score": round(severity_score, 2),
            "impact_score": round(impact_score, 2),
            "urgency_score": round(urgency_score, 2),
            "priority_score": priority_score,
        }
        
        return priority_score, breakdown
    
    @classmethod
    def get_priority_explanation(cls, breakdown: Dict[str, float]) -> str:
        """
        Generate human-readable explanation untuk priority score
        """
        severity = breakdown["severity_score"]
        impact = breakdown["impact_score"]
        urgency = breakdown["urgency_score"]
        total = breakdown["priority_score"]
        
        # Determine priority level
        if total >= 80:
            level = "SANGAT TINGGI"
        elif total >= 60:
            level = "TINGGI"
        elif total >= 40:
            level = "SEDANG"
        else:
            level = "RENDAH"
        
        explanation = (
            f"Prioritas: {level} (Score: {total}/100)\n"
            f"- Severity: {severity}/100 (bobot 40%)\n"
            f"- Impact: {impact}/100 (bobot 30%)\n"
            f"- Urgency: {urgency}/100 (bobot 30%)\n"
        )
        
        return explanation


def calculate_and_update_priority(db: Session, disaster: Disaster) -> Disaster:
    """
    Helper function untuk calculate priority dan update disaster
    Usage: Panggil setiap create/update disaster
    
    Args:
        db: SQLAlchemy session
        disaster: Disaster object (bisa existing atau baru)
    
    Returns:
        Disaster: Updated disaster dengan priority_score baru
    """
    priority_score, breakdown = PriorityScorer.calculate_priority(disaster)
    
    # Update priority score
    disaster.priority_score = priority_score
    
    # Commit ke database
    db.commit()
    db.refresh(disaster)
    
    return disaster
