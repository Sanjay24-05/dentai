from typing import Dict, Any

class AdviceEngine:
    DISEASE_DATABASE: Dict[str, Dict[str, Any]] = {
        "Dental Caries": {
            "description": "Localized destruction of susceptible dental hard tissues by acidic by-products from the bacterial fermentation of dietary carbohydrates. Commonly known as tooth decay or cavities.",
            "possible_causes": "Frequent intake of sugary/acidic foods, poor oral hygiene, lack of fluoride exposure, dry mouth (xerostomia), and acid-producing bacteria like Streptococcus mutans.",
            "recommended_treatment": "Dental fillings (composite or amalgam), crowns for extensive decay, root canal therapy if the decay reaches the pulp, or extraction in severe cases of tooth breakdown.",
            "lifestyle_recommendations": "Reduce snacking between meals, limit sugary and carbonated beverages, rinse with water after eating, and chew sugar-free gum containing xylitol.",
            "preventive_care": "Brush teeth twice daily with fluoride toothpaste, floss daily, use a fluoride mouthwash, and schedule professional dental cleanings and examinations every 6 months.",
            "urgency": "Routine",
            "default_severity": "Moderate"
        },
        "Gingivitis": {
            "description": "A mild, reversible form of periodontal disease causing inflammation of the gums (gingiva). Gums appear red, swollen, and bleed easily during brushing or flossing.",
            "possible_causes": "Plaque accumulation due to inadequate brushing and flossing, smoking/tobacco use, hormonal changes (pregnancy, menstruation), poor nutrition, and certain medications.",
            "recommended_treatment": "Professional dental scaling and root planing (cleaning) to remove plaque and tartar, antimicrobial mouth rinses, and instruction on improved home oral care techniques.",
            "lifestyle_recommendations": "Adopt a rigorous daily brushing and flossing schedule, consume vitamin C-rich foods, avoid smoking, and drink plenty of water to wash away plaque-forming food debris.",
            "preventive_care": "Brush with an electric or soft-bristled toothbrush at a 45-degree angle to the gumline twice daily, floss once daily, and use antiseptic mouthwash.",
            "urgency": "Routine",
            "default_severity": "Mild"
        },
        "Periodontitis": {
            "description": "A serious, progressive inflammatory disease of the supporting structures of the teeth (periodontium). Left untreated, it leads to bone loss, receding gums, and tooth mobility.",
            "possible_causes": "Untreated chronic gingivitis where plaque hardens into tartar (calculus) below the gumline, tobacco use, genetic susceptibility, uncontrolled diabetes, and compromised immunity.",
            "recommended_treatment": "Deep cleaning (scaling and root planing), local delivery of antimicrobials, periodontal flap surgery for deep pockets, bone or tissue grafts, and strict maintenance cleanings every 3 months.",
            "lifestyle_recommendations": "Absolutely quit smoking and tobacco use, maintain glycemic control (if diabetic), eat an anti-inflammatory diet rich in antioxidants, and monitor gum bleeding regularly.",
            "preventive_care": "Strict adherence to daily interdental cleaning (floss or interdental brushes), antiseptic mouthwash usage, and regular periodontal checkups with a dentist or periodontist.",
            "urgency": "Urgent",
            "default_severity": "Severe"
        },
        "Periapical Abscess": {
            "description": "A localized collection of pus at the root tip of a tooth, usually resulting from an infection that has spread from the tooth pulp. It can cause severe pain, swelling, and systemic symptoms.",
            "possible_causes": "Untreated dental caries reaching the dental pulp, cracked or fractured teeth exposing the root canal, failed root canal treatments, or severe trauma to the tooth.",
            "recommended_treatment": "Emergency drainage of the abscess, root canal therapy to save the tooth, extraction if the tooth is unrestorable, and a course of systemic antibiotics to prevent the infection from spreading.",
            "lifestyle_recommendations": "Apply cool compresses to the outside of the cheek for swelling, avoid hot or cold foods, chew on the opposite side of the mouth, and rinse with warm salt water.",
            "preventive_care": "Treat cavities and cracked teeth immediately, wear mouthguards during sports to prevent trauma, and get regular checkups to identify silent nerve damage early.",
            "urgency": "Emergency",
            "default_severity": "Severe"
        },
        "Impacted Tooth": {
            "description": "A tooth that is blocked from erupting fully or properly through the gums, most commonly wisdom teeth (third molars) or upper canines. Often grows at an angle, damaging adjacent teeth.",
            "possible_causes": "Lack of adequate space in the jaw bone, genetics, abnormal tooth positioning, or early loss of primary teeth leading to crowding.",
            "recommended_treatment": "Surgical extraction (common for wisdom teeth) if causing pain, infection, or crowding; orthodontic exposure and alignment for impacted canines.",
            "lifestyle_recommendations": "Use soft-food diets when experiencing tenderness in the back of the jaw, practice gentle brushing over the erupting site, and manage localized discomfort with over-the-counter pain relievers.",
            "preventive_care": "Monitor jaw development using periodic panoramic X-rays starting in early adolescence to plan extraction or orthodontic guidance before complications arise.",
            "urgency": "Routine",
            "default_severity": "Moderate"
        },
        "Dental Calculus": {
            "description": "Calcified dental plaque that forms on the teeth and gums. Also known as tartar, it provides a rough surface for further plaque accumulation and cannot be removed by brushing.",
            "possible_causes": "Mineralization of saliva mixed with neglected dental plaque, saliva high in calcium and phosphate content, and inadequate oral hygiene habits.",
            "recommended_treatment": "Professional scaling and polishing using manual or ultrasonic instruments by a dental hygienist or dentist.",
            "lifestyle_recommendations": "Drink water after meals, chew sugarless gum to stimulate saliva flow, and avoid stain-causing substances like coffee, tea, and tobacco which attach to tartar.",
            "preventive_care": "Use tartar-control toothpaste containing pyrophosphates, brush diligently twice daily, floss daily, and obtain professional cleaning every 6 months.",
            "urgency": "Routine",
            "default_severity": "Mild"
        }
    }

    @classmethod
    def get_advice(cls, disease_name: str) -> Dict[str, Any]:
        """
        Retrieve oral health advice for a given disease name.
        Uses fallback advice if the disease is not found.
        """
        # Case insensitive lookup
        matched_disease = None
        for name in cls.DISEASE_DATABASE.keys():
            if name.lower() == disease_name.lower():
                matched_disease = name
                break

        if matched_disease:
            return cls.DISEASE_DATABASE[matched_disease]
        
        # Fallback dictionary for unmapped detections
        return {
            "description": f"Detected signs of {disease_name}. A standard pathological evaluation is required.",
            "possible_causes": "Diverse dental etiologies, including plaque biofilm, genetic predisposition, and mechanical wear.",
            "recommended_treatment": "Clinical dental evaluation, diagnostic imaging review, and professional advice.",
            "lifestyle_recommendations": "Maintain balanced oral hygiene practices and avoid excessive load on the affected area.",
            "preventive_care": "Regular brushing, flossing, and semi-annual dental visits.",
            "urgency": "Routine",
            "default_severity": "Moderate"
        }

    @classmethod
    def get_supported_diseases(cls) -> list:
        return list(cls.DISEASE_DATABASE.keys())
