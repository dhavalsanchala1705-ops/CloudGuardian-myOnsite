# CloudGuardian Sentinel

## Problem Statement
CloudGuardian Sentinel is a cloud security platform designed to continuously monitor Infrastructure as Code (IaC) templates and live cloud resources across AWS and GCP. It aims to detect risky configurations, enforce auto-remediation, and maintain a full audit trail, ensuring that cloud resources are secure before deployment.

## Architecture Overview
The architecture of CloudGuardian Sentinel consists of several key components:

1. **Detection Layer**: 
   - **IaC Scan**: Scans Terraform files for vulnerabilities every 30 seconds.
   - **Runtime Cloud Scan**: Polls AWS and GCP resources concurrently to detect misconfigurations.

2. **Detection Rules**: 
   - Rules are defined in a YAML format, allowing for dynamic loading and modification without code changes.

3. **Remediation Engine**: 
   - Operates in two modes: Simulation (for demo purposes) and Production (for real remediation actions).

4. **Rollback System**: 
   - Allows for reverting changes made during remediation, ensuring safety and compliance.

5. **Audit Trail**: 
   - Maintains a detailed log of actions taken, including detections, alerts, and remediation efforts.

6. **Risk Scoring**: 
   - Calculates and displays risk scores based on detected violations.

7. **Alerting**: 
   - Notifies users of violations and actions taken through logs and potential webhook integrations.

8. **Event Timeline**: 
   - Tracks the lifecycle of each violation from detection to remediation.

9. **Resource Inventory API**: 
   - Provides an overview of cloud resources being monitored.

10. **Attack Simulator**: 
    - A demo feature that allows users to simulate vulnerabilities and observe the system's response.

11. **Scheduler**: 
    - Periodically triggers scans and alert generation without blocking on slow operations.

## Setup Instructions
1. **Clone the Repository**:
   ```
   git clone https://github.com/yourusername/cloudguardian-sentinel.git
   cd cloudguardian-sentinel
   ```

2. **Install Dependencies**:
   - For the backend:
     ```
     cd backend
     pip install -r requirements.txt
     ```
   - For the frontend:
     ```
     cd frontend
     npm install
     ```

3. **Configure Environment Variables**:
   - Copy the example environment file:
     ```
     cp .env.example .env
     ```
   - Update the `.env` file with your configuration settings.

4. **Run the Application**:
   - Start the backend:
     ```
     cd backend
     uvicorn app.main:app --reload
     ```
   - Start the frontend:
     ```
     cd frontend
     npm run dev
     ```

## Usage
- **CLI Commands**:
  - Scan Terraform files: `python cli/main.py scan`
  - Trigger remediation: `python cli/main.py remediate`
  - Rollback changes: `python cli/main.py rollback`
  - View audit logs: `python cli/main.py audit`
  - Check resource inventory: `python cli/main.py resources`
  - Simulate attacks: `python cli/main.py simulate`

- **API Endpoints**:
  - Health Check: `GET /health`
  - Violations: `GET /violations`
  - Audit Logs: `GET /audit`
  - Resource Inventory: `GET /resources`
  - Trigger Scan: `POST /scan`
  - Trigger Remediation: `POST /remediate`
  - Rollback Changes: `POST /rollback`
  - Simulate Attack: `POST /simulate-attack`

## Demo Instructions
To demonstrate CloudGuardian Sentinel:
1. Run the backend and frontend applications.
2. Use the CLI to simulate vulnerabilities in Terraform files.
3. Observe the detection, alert generation, and remediation processes in action.
4. Review the audit logs to see the actions taken by the system.

## Acknowledgments
This project is built with the aim of enhancing cloud security practices and ensuring that cloud resources are configured correctly before deployment. Contributions and feedback are welcome!

## License
This project is licensed under the MIT License. See the LICENSE file for details.