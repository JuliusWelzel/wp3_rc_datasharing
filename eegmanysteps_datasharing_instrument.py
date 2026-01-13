"""
EEGManySteps Data Sharing Form - REDCap Instrument

This module creates REDCap instruments based on the EEGManySteps Data Sharing Google Form.
"""

import pandas as pd


# Section 1: Data Sharing Eligibility
data_sharing_eligibility = pd.DataFrame({
    'field_name': [
        'record_id',
        'ds_header',
        'ds_data_ready',
        'ds_data_ready_other',
        'ds_sharing_restrictions',
        'ds_publicly_available'
    ],
    'field_label': [
        'Record ID',
        '<h2>Data Sharing Eligibility</h2>',
        'Is your data ready to be shared? We are only interested in datasets which have ethical approval to be shared publicly and are anonymized accordingly.',
        'Please specify (if other):',
        'Please provide any restrictions on the sharing agreement (e.g. only European servers).',
        'Is your dataset already publicly available? If so please share the link below.'
    ],
    'field_type': [
        'text',
        'descriptive',
        'radio',
        'text',
        'notes',
        'notes'
    ],
    'form_name': [
        'data_sharing_eligibility',
        'data_sharing_eligibility',
        'data_sharing_eligibility',
        'data_sharing_eligibility',
        'data_sharing_eligibility',
        'data_sharing_eligibility'
    ],
    'choices': [
        '',
        '',
        '1, Yes | 0, No | 99, Other',
        '',
        '',
        ''
    ],
    'required_field': [
        '',
        '',
        'y',
        '',
        '',
        ''
    ],
    'branching_logic': [
        '',
        '',
        '',
        '[ds_data_ready] = "99"',
        '',
        ''
    ]
})


# Section 2: Dataset Overview
dataset_overview = pd.DataFrame({
    'field_name': [
        'do_header',
        'do_num_participants',
        'do_groups',
        'do_tasks_conducted___1',
        'do_tasks_conducted___2',
        'do_tasks_conducted___3',
        'do_tasks_conducted___99',
        'do_tasks_other',
        'do_secondary_task_details',
        'do_age_range',
        'do_additional_tests___1',
        'do_additional_tests___2',
        'do_additional_tests___3',
        'do_additional_tests___4',
        'do_additional_tests___99',
        'do_additional_tests_other',
        'do_gait_protocol',
        'do_other_characterizations'
    ],
    'field_label': [
        '<h2>Dataset Overview</h2><p>The following questions should help us to understand what cohort is reflected in the data.</p>',
        'Number of participants',
        'Groups of participants. Please provide an overview of the groups tested and how many participants per group (E.g. 20 healthy young adults, 23 healthy older adults, 19 older hearing impaired)',
        'Overground walking',
        'Treadmill walking',
        'Secondary task',
        'Other',
        'If other tasks, please specify:',
        'If a secondary task has been conducted, please provide some details below.',
        'Age range in years (e.g. 22-35)',
        'NASA-TLX',
        'MDS-UPDRS',
        'MoCA',
        'I have too many to list here',
        'Other',
        'If other additional tests, please specify:',
        'Please provide a rough explanation of the gait protocol. (e.g., 10m up-and down the hallway for a total of 300m per condition)',
        'Other characterizations (e.g. Parkinson patients)'
    ],
    'field_type': [
        'descriptive',
        'text',
        'notes',
        'checkbox',
        'checkbox',
        'checkbox',
        'checkbox',
        'text',
        'notes',
        'text',
        'checkbox',
        'checkbox',
        'checkbox',
        'checkbox',
        'checkbox',
        'text',
        'notes',
        'notes'
    ],
    'form_name': [
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview',
        'dataset_overview'
    ],
    'choices': [
        '',
        '',
        '',
        '1, Overground walking',
        '1, Treadmill walking',
        '1, Secondary task',
        '1, Other',
        '',
        '',
        '',
        '1, NASA-TLX',
        '1, MDS-UPDRS',
        '1, MoCA',
        '1, I have too many to list here',
        '1, Other',
        '',
        '',
        ''
    ],
    'required_field': [
        '',
        'y',
        'y',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        'y',
        ''
    ],
    'branching_logic': [
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '[do_tasks_conducted___99] = "1"',
        '[do_tasks_conducted___3] = "1"',
        '',
        '',
        '',
        '',
        '',
        '',
        '[do_additional_tests___99] = "1"',
        '',
        ''
    ],
    'text_validation_type_or_show_slider_number': [
        '',
        'integer',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        ''
    ]
})


# Section 3: EEG Data
eeg_data = pd.DataFrame({
    'field_name': [
        'eeg_header',
        'eeg_num_channels',
        'eeg_sampling_rate',
        'eeg_electrode_type',
        'eeg_acquisition_system'
    ],
    'field_label': [
        '<h2>EEG Data</h2><p>The following questions should help us to understand how EEG data has been recorded.</p>',
        'Number of channels',
        'Sampling rate of the EEG (in Hz)',
        'Type of electrodes used (e.g., active, passive, sponge, gel)',
        'System used for EEG data acquisition (e.g. TMSi, mbt)'
    ],
    'field_type': [
        'descriptive',
        'text',
        'text',
        'text',
        'text'
    ],
    'form_name': [
        'eeg_data',
        'eeg_data',
        'eeg_data',
        'eeg_data',
        'eeg_data'
    ],
    'choices': [
        '',
        '',
        '',
        '',
        ''
    ],
    'required_field': [
        '',
        'y',
        'y',
        '',
        ''
    ],
    'text_validation_type_or_show_slider_number': [
        '',
        'integer',
        'integer',
        '',
        ''
    ]
})


# Section 4: Gait/Motion Data
gait_data = pd.DataFrame({
    'field_name': [
        'gait_header',
        'gait_motion_data_form___1',
        'gait_motion_data_form___2',
        'gait_motion_data_form___99',
        'gait_motion_data_form_other',
        'gait_acquisition_type___1',
        'gait_acquisition_type___2',
        'gait_acquisition_type___3',
        'gait_acquisition_type___99',
        'gait_acquisition_type_other',
        'gait_acquisition_system',
        'gait_body_parts___1',
        'gait_body_parts___2',
        'gait_body_parts___3',
        'gait_body_parts___4',
        'gait_body_parts___99',
        'gait_body_parts_other'
    ],
    'field_label': [
        '<h2>Gait Data</h2><p>The following questions should help us to understand how gait data has been recorded.</p>',
        'Raw time-series data',
        'Gait events',
        'Other',
        'If other motion data form, please specify:',
        'Optical motion capture',
        'Inertial measurement units',
        'Video based landmarks',
        'Other',
        'If other acquisition type, please specify:',
        'System used for motion data acquisition (e.g. Qualisys, Vicon)',
        'Head',
        'Foot or feet',
        'Lower back',
        'Chest',
        'Other',
        'If other body parts, please specify:'
    ],
    'field_type': [
        'descriptive',
        'checkbox',
        'checkbox',
        'checkbox',
        'text',
        'checkbox',
        'checkbox',
        'checkbox',
        'checkbox',
        'text',
        'text',
        'checkbox',
        'checkbox',
        'checkbox',
        'checkbox',
        'checkbox',
        'text'
    ],
    'form_name': [
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data',
        'gait_data'
    ],
    'choices': [
        '',
        '1, Raw time-series data',
        '1, Gait events',
        '1, Other',
        '',
        '1, Optical motion capture',
        '1, Inertial measurement units',
        '1, Video based landmarks',
        '1, Other',
        '',
        '',
        '1, Head',
        '1, Foot or feet',
        '1, Lower back',
        '1, Chest',
        '1, Other',
        ''
    ],
    'required_field': [
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        ''
    ],
    'branching_logic': [
        '',
        '',
        '',
        '',
        '[gait_motion_data_form___99] = "1"',
        '[gait_motion_data_form___1] = "1"',
        '[gait_motion_data_form___1] = "1"',
        '[gait_motion_data_form___1] = "1"',
        '[gait_motion_data_form___1] = "1"',
        '[gait_acquisition_type___99] = "1"',
        '',
        '',
        '',
        '',
        '',
        '',
        '[gait_body_parts___99] = "1"'
    ],
    'field_annotation': [
        '',
        '@NONEOFTHEABOVE',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        ''
    ]
})


# Section 5: Data Curation
data_curation = pd.DataFrame({
    'field_name': [
        'dc_header',
        'dc_sync_method___1',
        'dc_sync_method___2',
        'dc_sync_method___99',
        'dc_sync_method_other',
        'dc_bids_format',
        'dc_bids_format_other',
        'dc_concerns',
        'dc_contact_email'
    ],
    'field_label': [
        '<h2>Data Curation</h2><p>In the following, we want to understand how the data is currently stored.</p>',
        'LabStreamingLayer',
        'TTL pulses',
        'Other',
        'If other synchronization method, please specify:',
        'Has the data been converted into the BIDS format?',
        'Please specify BIDS format details (if other):',
        'Now that you filled out the form, are there any concerns you would like to tell us regarding data sharing? (e.g. personally identifiable data such as video footage for mocap / eye tracking)',
        'Contact - please provide an email address we can use to contact you'
    ],
    'field_type': [
        'descriptive',
        'checkbox',
        'checkbox',
        'checkbox',
        'text',
        'radio',
        'text',
        'notes',
        'text'
    ],
    'form_name': [
        'data_curation',
        'data_curation',
        'data_curation',
        'data_curation',
        'data_curation',
        'data_curation',
        'data_curation',
        'data_curation',
        'data_curation'
    ],
    'choices': [
        '',
        '1, LabStreamingLayer',
        '1, TTL pulses',
        '1, Other',
        '',
        '1, Both EEG and motion | 2, EEG only | 3, Motion only | 0, No | 99, Other',
        '',
        '',
        ''
    ],
    'required_field': [
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        ''
    ],
    'branching_logic': [
        '',
        '',
        '',
        '',
        '[dc_sync_method___99] = "1"',
        '',
        '[dc_bids_format] = "99"',
        '',
        ''
    ],
    'text_validation_type_or_show_slider_number': [
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        'email'
    ]
})


# Thank You Section (optional descriptive field)
thank_you = pd.DataFrame({
    'field_name': ['dc_thank_you'],
    'field_label': ['<h2>Thank You</h2><p>We really appreciate you taking the time to fill in this form. We will be in touch with you soon :)</p>'],
    'field_type': ['descriptive'],
    'form_name': ['data_curation'],
    'choices': ['']
})


def get_all_instruments():
    """
    Combine all instrument sections into a single DataFrame for REDCap upload.
    
    Returns:
        pd.DataFrame: Complete REDCap data dictionary
    """
    all_instruments = pd.concat([
        data_sharing_eligibility,
        dataset_overview,
        eeg_data,
        gait_data,
        data_curation,
        thank_you
    ], ignore_index=True)
    
    # Fill NaN values with empty strings
    all_instruments = all_instruments.fillna('')
    
    return all_instruments


def upload_to_redcap(api_url: str, api_token: str):
    """
    Upload the EEGManySteps Data Sharing instruments to REDCap.
    
    Args:
        api_url: REDCap API URL
        api_token: REDCap API token
    """
    from redcap import Project
    
    all_instruments = get_all_instruments()
    
    project = Project(api_url, api_token)
    project.import_metadata(all_instruments, import_format='df')
    
    print("Successfully uploaded EEGManySteps Data Sharing instruments to REDCap!")



