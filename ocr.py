from typing import Dict, Any
from PIL import Image
import io
import os
import sys

try:
	import pytesseract
	_TESS_AVAILABLE = True
	# Try to auto-configure local tesseract.exe if not on PATH
	try:
		if not getattr(pytesseract, 'tesseract_cmd', None):
			ra_candidates = [
				os.path.join(os.getcwd(), 'tesseract.exe'),
				os.path.join(os.getcwd(), 'Tesseract-OCR', 'tesseract.exe'),
				os.path.join(os.getcwd(), 'bin', 'tesseract.exe')
			]
			for cand in ra_candidates:
				if os.path.exists(cand):
					pytesseract.pytesseract.tesseract_cmd = cand
					break
	except Exception:
		pass
except Exception:
	_TESS_AVAILABLE = False


def extract_text_from_image_bytes(image_bytes: bytes, lang: str = 'eng') -> Dict[str, Any]:
	"""
	Extract text from image bytes using Tesseract OCR via pytesseract.
	Returns dict with ok, text, error, engine flags. Gracefully handles missing tesseract binary.
	"""
	result: Dict[str, Any] = {"ok": False, "text": "", "error": None, "engine": {"pytesseract": _TESS_AVAILABLE}}
	if not _TESS_AVAILABLE:
		result["error"] = "pytesseract not installed"
		return result
	try:
		with Image.open(io.BytesIO(image_bytes)) as im:
			# Convert to RGB to normalize
			img = im.convert('RGB')
			text = pytesseract.image_to_string(img, lang=lang)
			result["ok"] = True
			result["text"] = text.strip()
			return result
	except pytesseract.TesseractNotFoundError:
		result["error"] = "Tesseract binary not found. Install Tesseract and ensure it's in PATH or place tesseract.exe in project root/Tesseract-OCR/."
		return result
	except Exception as e:
		result["error"] = str(e)
		return result
