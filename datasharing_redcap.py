"""
EEGManySteps Data Sharing Form - REDCap Instruments

Based on: https://forms.gle/GR2igbwevEmaxZ3F8
"""

import pandas as pd
import os
from redcap import Project

# =============================================================================
# Section 1: Data Sharing Eligibility
# =============================================================================
data_sharing_eligibility = pd.DataFrame({
    'field_name': [
        'record_id',
        'ds_data_ready',
        'ds_data_ready_other',
        'ds_sharing_restrictions',
        'ds_publicly_available'
    ],
    'field_label': [
        'Record ID',
        'Is your data ready to be shared? We are only interested in datasets which have ethical approval to be shared publicly and are anonymized accordingly.',
        'Please specify (if other):',
        'Please provide any restrictions on the sharing agreement (e.g. only European servers).',
        'Is your dataset already publicly available? If so please share the link below.'
    ],
    'field_type': ['text', 'radio', 'text', 'notes', 'notes'],
    'form_name': ['data_sharing_eligibility'] * 5,
    'choices': ['', '1, Yes | 0, No | 99, Other', '', '', ''],
    'required_field': ['', 'y', '', '', ''],
    'branching_logic': ['', '', '[ds_data_ready] = "99"', '', ''],
    'text_validation_type_or_show_slider_number': ['', '', '', '', '']
}, columns=['field_name', 'form_name', 'field_type', 'field_label', 'choices', 'text_validation_type_or_show_slider_number', 'branching_logic', 'required_field'])

# =============================================================================
# Section 2: Dataset Overview
# =============================================================================
dataset_overview = pd.DataFrame({
    'field_name': [
        'do_num_participants',
        'do_groups',
        'do_tasks_conducted',
        'do_tasks_other',
        'do_secondary_task_details',
        'do_age_range',
        'do_additional_tests',
        'do_additional_tests_other',
        'do_gait_protocol',
        'do_other_characterizations'
    ],
    'field_label': [
        'Number of participants',
        'Groups of participants. Please provide an overview of the groups tested and how many participants per group (E.g. 20 healthy young adults, 23 healthy older adults, 19 older hearing impaired)',
        'Tasks conducted',
        'If other tasks, please specify:',
        'If a secondary task has been conducted, please provide some details below.',
        'Age range in years (e.g. 22-35)',
        'Please provide additional tests you would be willing to share',
        'If other additional tests, please specify:',
        'Please provide a rough explanation of the gait protocol. (e.g., 10m up-and down the hallway for a total of 300m per condition)',
        'Other characterizations (e.g. Parkinson patients)'
    ],
    'field_type': ['text', 'notes', 'checkbox', 'text', 'notes', 'text', 'checkbox', 'text', 'notes', 'notes'],
    'form_name': ['dataset_overview'] * 10,
    'choices': [
        '',
        '',
        '1, Overground walking | 2, Treadmill walking | 3, Secondary task | 99, Other',
        '',
        '',
        '',
        '1, NASA-TLX | 2, MDS-UPDRS | 3, MoCA | 4, I have too many to list here | 99, Other',
        '',
        '',
        ''
    ],
    'required_field': ['y', 'y', 'y', '', '', '', '', '', 'y', ''],
    'branching_logic': [
        '',
        '',
        '',
        '[do_tasks_conducted(99)] = "1"',
        '[do_tasks_conducted(3)] = "1"',
        '',
        '',
        '[do_additional_tests(99)] = "1"',
        '',
        ''
    ],
    'text_validation_type_or_show_slider_number': ['integer', '', '', '', '', '', '', '', '', '']
}, columns=['field_name', 'form_name', 'field_type', 'field_label', 'choices', 'text_validation_type_or_show_slider_number', 'branching_logic', 'required_field'])

# =============================================================================
# Section 3: EEG Data
# =============================================================================
eeg_data = pd.DataFrame({
    'field_name': [
        'eeg_num_channels',
        'eeg_sampling_rate',
        'eeg_electrode_type',
        'eeg_acquisition_system'
    ],
    'field_label': [
        'Number of channels',
        'Sampling rate of the EEG (in Hz)',
        'Type of electrodes used (e.g., active, passive, sponge, gel)',
        'System used for EEG data acquisition (e.g. TMSi, mbt)'
    ],
    'field_type': ['text', 'text', 'text', 'text'],
    'form_name': ['eeg_data'] * 4,
    'choices': ['', '', '', ''],
    'required_field': ['y', 'y', '', ''],
    'branching_logic': ['', '', '', ''],
    'text_validation_type_or_show_slider_number': ['integer', 'integer', '', '']
}, columns=['field_name', 'form_name', 'field_type', 'field_label', 'choices', 'text_validation_type_or_show_slider_number', 'branching_logic', 'required_field'])

# =============================================================================
# Section 4: Gait/Motion Data
# =============================================================================
gait_data = pd.DataFrame({
    'field_name': [
        'gait_motion_data_form',
        'gait_motion_data_form_other',
        'gait_acquisition_type',
        'gait_acquisition_type_other',
        'gait_acquisition_system',
        'gait_body_parts',
        'gait_body_parts_other'
    ],
    'field_label': [
        'In what form is motion data available?',
        'If other motion data form, please specify:',
        'If raw time series motion data is available, what type of acquisition was used?',
        'If other acquisition type, please specify:',
        'System used for motion data acquisition (e.g. Qualisys, Vicon)',
        'Has there been tracking of one or more of the following body parts?',
        'If other body parts, please specify:'
    ],
    'field_type': ['checkbox', 'text', 'checkbox', 'text', 'text', 'checkbox', 'text'],
    'form_name': ['gait_data'] * 7,
    'choices': [
        '1, Raw time-series data | 2, Gait events | 99, Other',
        '',
        '1, Optical motion capture | 2, Inertial measurement units | 3, Video based landmarks | 99, Other',
        '',
        '',
        '1, Head | 2, Foot or feet | 3, Lower back | 4, Chest | 99, Other',
        ''
    ],
    'required_field': ['y', '', '', '', '', 'y', ''],
    'branching_logic': [
        '',
        '[gait_motion_data_form(99)] = "1"',
        '[gait_motion_data_form(1)] = "1"',
        '[gait_acquisition_type(99)] = "1"',
        '',
        '',
        '[gait_body_parts(99)] = "1"'
    ],
    'text_validation_type_or_show_slider_number': ['', '', '', '', '', '', '']
}, columns=['field_name', 'form_name', 'field_type', 'field_label', 'choices', 'text_validation_type_or_show_slider_number', 'branching_logic', 'required_field'])

# =============================================================================
# Section 5: Data Curation
# =============================================================================
data_curation = pd.DataFrame({
    'field_name': [
        'dc_sync_method',
        'dc_sync_method_other',
        'dc_bids_format',
        'dc_bids_format_other',
        'dc_concerns',
        'dc_contact_email'
    ],
    'field_label': [
        'What did you use to synchronise the EEG and motion data?',
        'If other synchronization method, please specify:',
        'Has the data been converted into the BIDS format?',
        'Please specify BIDS format details (if other):',
        'Now that you filled out the form, are there any concerns you would like to tell us regarding data sharing? (e.g. personally identifiable data such as video footage for mocap / eye tracking)',
        'Contact - please provide an email address we can use to contact you'
    ],
    'field_type': ['checkbox', 'text', 'radio', 'text', 'notes', 'text'],
    'form_name': ['data_curation'] * 6,
    'choices': [
        '1, LabStreamingLayer | 2, TTL pulses | 99, Other',
        '',
        '1, Both EEG and motion | 2, EEG only | 3, Motion only | 0, No | 99, Other',
        '',
        '',
        ''
    ],
    'required_field': ['y', '', '', '', '', ''],
    'branching_logic': [
        '',
        '[dc_sync_method(99)] = "1"',
        '',
        '[dc_bids_format] = "99"',
        '',
        ''
    ],
    'text_validation_type_or_show_slider_number': ['', '', '', '', '', 'email']
}, columns=['field_name', 'form_name', 'field_type', 'field_label', 'choices', 'text_validation_type_or_show_slider_number', 'branching_logic', 'required_field'])

# =============================================================================
# Combine all instruments
# =============================================================================
# Rename 'choices' to REDCap's expected column name
all_dfs = []
for df in [data_sharing_eligibility, dataset_overview, eeg_data, gait_data, data_curation]:
    df_copy = df.copy()
    df_copy.rename(columns={'choices': 'select_choices_or_calculations'}, inplace=True)
    
    # Add missing REDCap columns with empty values
    for col in ['section_header', 'field_note', 'text_validation_min', 'text_validation_max', 
                'identifier', 'custom_alignment', 'question_number', 'matrix_group_name', 
                'matrix_ranking', 'field_annotation']:
        if col not in df_copy.columns:
            df_copy[col] = ''
    
    all_dfs.append(df_copy)

all_instruments = pd.concat(all_dfs, ignore_index=True).fillna('')

# Ensure REDCap standard column order (matching export_metadata output)
redcap_column_order = [
    'field_name',
    'form_name',
    'section_header',
    'field_type',
    'field_label',
    'select_choices_or_calculations',
    'field_note',
    'text_validation_type_or_show_slider_number',
    'text_validation_min',
    'text_validation_max',
    'identifier',
    'branching_logic',
    'required_field',
    'custom_alignment',
    'question_number',
    'matrix_group_name',
    'matrix_ranking',
    'field_annotation'
]

all_instruments = all_instruments[redcap_column_order]

# =============================================================================
# Upload to REDCap (uncomment and fill in your credentials)
# =============================================================================
api_url = 'https://redcapdev.uol.de/api/'
RC_API_KEY = os.getenv("RC_API_KEY")
project = Project(api_url, RC_API_KEY)
project.import_metadata(all_instruments, import_format='df')

