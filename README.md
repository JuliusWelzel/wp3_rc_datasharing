# EEGManySteps Data Sharing REDCap Form

REDCap instrument for collecting data sharing information from EEGManySteps participants.

## Setup

1. Install dependencies:
   ```bash
   pip install pandas pycap
   ```

2. Set your REDCap API key as an environment variable:
   ```bash
   export RC_API_KEY="your_api_key_here"
   ```

## Usage

Run the script to import metadata into REDCap:

```python
python datasharing_redcap.py
```

## Structure

The form collects information across 5 sections:
- Data Sharing Eligibility
- Dataset Overview
- EEG Data
- Gait/Motion Data
- Data Curation
