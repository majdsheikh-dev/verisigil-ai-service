from utils.response_builder import build_analysis_response


async def run_full_analysis(image):
    filename = image.filename.lower()

    # Integration point for real models. Keep the /ai/full-analysis contract stable
    # so Node and the frontend do not need changes when model code is swapped in.

    if "fake" in filename or "copy" in filename:
        return build_analysis_response(
            status="counterfeit",
            status_label="Counterfeit",
            confidence=0.91,
            brand_name="Nike",
            similarity_score=0.38,
            source_type="website",
            source_url="https://example.com/fake-product",
            notes="Low similarity with official logo.",
            cropped_logo_path=None,
        )

    if "sus" in filename or "susp" in filename:
        return build_analysis_response(
            status="suspicious",
            status_label="Suspicious",
            confidence=0.77,
            brand_name="Nike",
            similarity_score=0.69,
            source_type="marketplace",
            source_url="https://example.com/suspicious-product",
            notes="Suspicious visual similarity.",
            cropped_logo_path=None,
        )

    return build_analysis_response(
        status="authentic",
        status_label="Authentic",
        confidence=0.96,
        brand_name="Nike",
        similarity_score=0.93,
        source_type="official",
        source_url=None,
        notes="High similarity with reference logo.",
        cropped_logo_path=None,
    )
