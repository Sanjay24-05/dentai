from typing import Optional, Dict, Any

class ToothMapper:
    @staticmethod
    def map_coordinates(norm_x: float, norm_y: float) -> Optional[int]:
        """
        Maps normalized X, Y coordinates (0.0 to 1.0) of a dental panoramic 
        radiograph to a specific tooth index based on the FDI World Dental Federation notation.
        
        Radiological orientation:
          - Left side of image (norm_x < 0.5) corresponds to the Patient's RIGHT side.
          - Right side of image (norm_x >= 0.5) corresponds to the Patient's LEFT side.
          - Top half (norm_y < 0.55) is the UPPER jaw.
          - Bottom half (norm_y >= 0.55) is the LOWER jaw.
        """
        # Ensure values are clamped between 0 and 1
        x = max(0.0, min(1.0, norm_x))
        y = max(0.0, min(1.0, norm_y))

        # Upper Jaw
        if y < 0.55:
            # Patient's Right (Quadrant 1: Teeth 18 to 11) - Left side of image
            if x < 0.50:
                if x < 0.06:   return 18  # Third Molar (Wisdom)
                elif x < 0.12: return 17  # Second Molar
                elif x < 0.18: return 16  # First Molar
                elif x < 0.24: return 15  # Second Premolar
                elif x < 0.30: return 14  # First Premolar
                elif x < 0.36: return 13  # Canine
                elif x < 0.43: return 12  # Lateral Incisor
                else:          return 11  # Central Incisor
            # Patient's Left (Quadrant 2: Teeth 21 to 28) - Right side of image
            else:
                if x < 0.57:   return 21  # Central Incisor
                elif x < 0.64: return 22  # Lateral Incisor
                elif x < 0.70: return 23  # Canine
                elif x < 0.76: return 24  # First Premolar
                elif x < 0.82: return 25  # Second Premolar
                elif x < 0.88: return 26  # First Molar
                elif x < 0.94: return 27  # Second Molar
                else:          return 28  # Third Molar (Wisdom)

        # Lower Jaw
        else:
            # Patient's Right (Quadrant 4: Teeth 48 to 41) - Left side of image
            if x < 0.50:
                if x < 0.06:   return 48  # Third Molar (Wisdom)
                elif x < 0.12: return 47  # Second Molar
                elif x < 0.18: return 46  # First Molar
                elif x < 0.24: return 45  # Second Premolar
                elif x < 0.30: return 44  # First Premolar
                elif x < 0.36: return 43  # Canine
                elif x < 0.43: return 42  # Lateral Incisor
                else:          return 41  # Central Incisor
            # Patient's Left (Quadrant 3: Teeth 31 to 38) - Right side of image
            else:
                if x < 0.57:   return 31  # Central Incisor
                elif x < 0.64: return 32  # Lateral Incisor
                elif x < 0.70: return 33  # Canine
                elif x < 0.76: return 34  # First Premolar
                elif x < 0.82: return 35  # Second Premolar
                elif x < 0.88: return 36  # First Molar
                elif x < 0.94: return 37  # Second Molar
                else:          return 38  # Third Molar (Wisdom)

    @classmethod
    def get_tooth_label(cls, tooth_number: Optional[int]) -> str:
        """
        Returns a friendly label describing the tooth (e.g. "Tooth 18 (Upper Right Wisdom)")
        """
        if not tooth_number:
            return "General Oral Cavity"

        descriptions = {
            18: "Upper Right Third Molar (Wisdom)",
            17: "Upper Right Second Molar",
            16: "Upper Right First Molar",
            15: "Upper Right Second Premolar",
            14: "Upper Right First Premolar",
            13: "Upper Right Canine",
            12: "Upper Right Lateral Incisor",
            11: "Upper Right Central Incisor",
            
            21: "Upper Left Central Incisor",
            22: "Upper Left Lateral Incisor",
            23: "Upper Left Canine",
            24: "Upper Left First Premolar",
            25: "Upper Left Second Premolar",
            26: "Upper Left First Molar",
            27: "Upper Left Second Molar",
            28: "Upper Left Third Molar (Wisdom)",
            
            31: "Lower Left Central Incisor",
            32: "Lower Left Lateral Incisor",
            33: "Lower Left Canine",
            34: "Lower Left First Premolar",
            35: "Lower Left Second Premolar",
            36: "Lower Left First Molar",
            37: "Lower Left Second Molar",
            38: "Lower Left Third Molar (Wisdom)",
            
            41: "Lower Right Central Incisor",
            42: "Lower Right Lateral Incisor",
            43: "Lower Right Canine",
            44: "Lower Right First Premolar",
            45: "Lower Right Second Premolar",
            46: "Lower Right First Molar",
            47: "Lower Right Second Molar",
            48: "Lower Right Third Molar (Wisdom)",
        }

        desc = descriptions.get(tooth_number, "Unknown Tooth")
        return f"Tooth {tooth_number} ({desc})"
