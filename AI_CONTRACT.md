# Verisigil AI Contract

This document defines the stable contract between the Node.js backend and the FastAPI AI service.

## Endpoint

`POST /ai/full-analysis`

The Node backend calls this endpoint when the frontend submits `POST /api/logos/check`.

## Request

The request must be `multipart/form-data`.

Required field:

- `image`: the uploaded product/logo image

Do not rename this field. The Node backend currently sends the file as `image`.

## Response

The AI service must return JSON with this shape:

```json
{
  "status": "authentic",
  "statusLabel": "Authentic",
  "confidence": 0.96,
  "brandName": "Nike",
  "similarityScore": 0.93,
  "sourceType": "official",
  "sourceUrl": "https://example.com/source",
  "notes": "some explanation",
  "croppedLogoPath": null
}
```

Allowed `status` values:

- `authentic`
- `suspicious`
- `counterfeit`
- `no_logo_detected`
- `error`

Expected `sourceType` values:

- `official`
- `website`
- `marketplace`
- `social`

`sourceUrl` and `croppedLogoPath` may be `null`.

## Model Integration Point

Real AI models should be connected inside:

`services/analysis_pipeline.py`

Suggested internal steps:

- Run logo detection.
- Crop or locate the detected logo if needed.
- Run logo similarity against known references.
- Run fake/source/account detection when relevant.
- Return the canonical response using `utils/response_builder.py`.

## What Must Not Change

- Do not change `POST /ai/full-analysis`.
- Do not rename multipart field `image`.
- Do not rename response fields.
- Do not require the frontend to call the AI service directly.
- Do not require frontend or Node changes when real models replace the mock logic.
- Do not return a different top-level response wrapper.

Keeping this contract stable lets the real AI models be swapped in without breaking the current React and Node integration.
