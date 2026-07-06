import os
import cv2
import numpy as np
from PIL import Image
from typing import Dict, Any, Tuple

try:
    import pydicom
    DICOM_SUPPORTED = True
except ImportError:
    DICOM_SUPPORTED = False


class DicomService:
    @staticmethod
    def is_dicom_file(file_path: str) -> bool:
        """
        Quick check if the file format has a DICOM signature.
        """
        if not os.path.exists(file_path):
            return False
        
        # Check standard extension
        if file_path.lower().endswith(('.dcm', '.dicom')):
            return True
            
        # Or check binary preamble (128 bytes of prefix followed by 'DICM')
        try:
            with open(file_path, 'rb') as f:
                f.seek(128)
                magic = f.read(4)
                return magic == b'DICM'
        except Exception:
            return False

    @classmethod
    def process_dicom(cls, dicom_path: str, output_png_path: str) -> Tuple[bool, Dict[str, Any], str]:
        """
        Reads a DICOM file, normalizes its pixel content to 8-bit grayscale,
        inverts if necessary (MONOCHROME1), writes a standard PNG image, and
        extracts embedded metadata.

        Returns:
            Tuple[success_boolean, metadata_dict, error_message]
        """
        if not DICOM_SUPPORTED:
            return False, {}, "DICOM library 'pydicom' is not installed in the environment."

        try:
            # Read DICOM dataset
            ds = pydicom.dcmread(dicom_path)
            
            # 1. Extract and process the pixel array
            if not hasattr(ds, 'pixel_array'):
                return False, {}, "The uploaded DICOM file does not contain a pixel array dataset."

            pixels = ds.pixel_array.astype(float)
            
            # Normalize to 0-255 range
            p_min = pixels.min()
            p_max = pixels.max()
            p_range = p_max - p_min
            
            if p_range == 0:
                # Flat/blank image
                normalized = np.zeros(pixels.shape, dtype=np.uint8)
            else:
                normalized = ((pixels - p_min) / p_range) * 255.0
                normalized = normalized.astype(np.uint8)

            # Check Photometric Interpretation for Monochrome inversion
            # MONOCHROME1: minimum value should be displayed as white, maximum as black (needs inversion)
            # MONOCHROME2: minimum value is black, maximum is white (standard)
            photo_interpret = getattr(ds, 'PhotometricInterpretation', 'MONOCHROME2')
            if str(photo_interpret).upper() == 'MONOCHROME1':
                normalized = 255 - normalized

            # Write standard grayscale image
            os.makedirs(os.path.dirname(output_png_path), exist_ok=True)
            cv2.imwrite(output_png_path, normalized)

            # 2. Extract Metadata
            metadata = {}
            
            # Patient Name
            p_name = getattr(ds, 'PatientName', 'Anonymous Patient')
            if p_name:
                # DICOM stores name as Last^First^Middle. Clean this format.
                cleaned_name = str(p_name).replace('^', ' ').strip()
                metadata['patient_name'] = cleaned_name or 'Anonymous Patient'
            else:
                metadata['patient_name'] = 'Anonymous Patient'

            # Patient Sex / Age / ID
            metadata['patient_id'] = str(getattr(ds, 'PatientID', 'N/A'))
            metadata['patient_sex'] = str(getattr(ds, 'PatientSex', 'N/A'))
            metadata['patient_age'] = str(getattr(ds, 'PatientAge', 'N/A'))
            
            # Study Date
            study_date = getattr(ds, 'StudyDate', '')
            if study_date:
                try:
                    # DICOM format is YYYYMMDD, convert to YYYY-MM-DD
                    formatted_date = f"{study_date[0:4]}-{study_date[4:6]}-{study_date[6:8]}"
                    metadata['study_date'] = formatted_date
                except Exception:
                    metadata['study_date'] = str(study_date)
            else:
                metadata['study_date'] = 'N/A'

            return True, metadata, ""

        except Exception as e:
            return False, {}, f"Error reading or processing DICOM: {str(e)}"
