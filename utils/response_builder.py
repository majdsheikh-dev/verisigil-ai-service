def build_analysis_response(
    status="error",
    status_label="Error",
    confidence=0.0,
    brand_name=None,
    similarity_score=None,
    source_type=None,
    source_url=None,
    notes=None,
    cropped_logo_path=None,
):
    # Canonical AI response consumed by the Node backend. Keep these keys stable.
    return {
        "status": status,
        "statusLabel": status_label,
        "confidence": confidence,
        "brandName": brand_name,
        "similarityScore": similarity_score,
        "sourceType": source_type,
        "sourceUrl": source_url,
        "notes": notes,
        "croppedLogoPath": cropped_logo_path,
    }
