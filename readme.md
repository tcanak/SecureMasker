# SecureMasker: Local Data Anonymization Tool

SecureMasker is a utility tool developed to anonymize sensitive data (PII) entirely within the local network (on-premise), without the data leaving the organization or reaching the internet. It provides a professional solution for sanitizing sensitive information in log files, database dumps, or text-based documents, especially for KVKK and GDPR compliance processes.

## Core Features

- Fully Local Processing: The data processing logic runs entirely on the local machine; no external API calls are made, and data is not transmitted outside the browser.
- Air-Gapped Compatibility: Optimized to operate in systems with restricted internet access or in completely isolated closed-circuit environments.
- Flexible Data Recognition: Detects critical data types such as National IDs (TCKN), IBANs, Credit Card numbers, IP addresses, and contact information using its Regex-based engine.
- Dual-Channel Anonymization: Supports direct masking or reversible tokenization (UUID) methods based on requirements.
- Automated Reporting: Saves processing results and statistics as a report under the user directory.

## Architecture

The application is built on a Python/FastAPI backend and a modern HTML5/JS frontend architecture, balancing performance and a lightweight footprint. It contains no external font or library dependencies; thus, no visual loss occurs in isolated systems.

## Releases and Installation Policy

The project is provided in two different versions depending on deployment scenarios:

### v1.1 - Standalone Version
This version includes all library dependencies within the package. It requires no internet connection at any stage.

1. Extract the archive to a local directory.
2. Run the `install.bat` file (Virtual environment setup will be completed automatically using local packages).
3. Start the application using the `run.bat` file.

### v1.0 - External Version
The base version that requires downloading dependencies during the installation.

1. Run the `download_wheels.bat` file on a machine with internet access to download the requirements.
2. Transfer the prepared folder to the target system (air-gapped).
3. Follow the `install.bat` and then `run.bat` commands.

## Usage Guide

Upon starting the application, the control panel will open via your system's default browser.

- Data Input: Drag and drop the file to be analyzed (TXT, CSV, XML, JSON, LOG) into the interface.
- Method Selection: Choose either masking or tokenization options according to your business requirements.
- Result and Output: Once processing is complete, you can preview the results via the interface and download the anonymized file.
- Save Location: All process outputs are automatically archived in the PII_Anonymizer_Output folder on your system.

## Legal Note and Disclaimer

This tool is a technical utility designed to facilitate data anonymization processes. Detection rates may vary depending on the complexity of the dataset. Manual verification and auditing of results are recommended for critical operations.

---
Developer: Tarık Cihangir Çanak
Contact: [LinkedIn](https://www.linkedin.com/in/tcanak/)
