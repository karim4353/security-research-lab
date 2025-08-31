# Security Guidelines

   The `security-research-lab/` project is designed for **controlled lab environments only** to support educational security research. This document outlines security considerations and best practices to ensure safe and responsible use of the project, protecting the lab environment and preventing misuse of sensitive components.

   ## General Security Practices

   - **Isolated Lab Environment**:
     - Deploy the project in a secure, isolated lab network with no external connectivity to prevent accidental exposure.
     - Use virtual machines or containers (e.g., Docker, VMware) with restricted permissions to isolate experiments.
     - Ensure firewalls block all non-essential traffic to and from the lab environment.

   - **Access Control**:
     - Restrict access to the project to authorized researchers with lab credentials.
     - Use strong passwords and two-factor authentication for lab systems.
     - Store sensitive files (e.g., `server.crt`, `server.key`) in a secure location with restricted access.

   - **Data Handling**:
     - Use only synthetic or lab-generated data in `data/sample_traffic/` to avoid handling real-world sensitive data.
     - Regularly sanitize `data/models/` and temporary files to prevent data leakage.
     - Encrypt datasets and models if stored outside the lab environment.

   ## Sensitive Code in `research-only/`

   The `research-only/` directory contains sensitive code (`client.c`, `server.py`) for educational analysis. These files simulate potentially malicious behaviors for study and must be handled with extreme caution:

   - **Isolation**:
     - Run `research-only/client.c` and `server.py` only in a sandboxed environment (e.g., a dedicated VM with no network access except to lab servers).
     - Do not compile or execute `client.c` outside a controlled lab.

   - **Network Security**:
     - If studying `research-only/server.py`, ensure it runs on a non-public IP (e.g., `127.0.0.1`) and port (e.g., 4444).
     - Use TLS certificates (`server.crt`, `server.key`) generated specifically for the lab, and never reuse certificates across experiments.
     - Monitor network traffic to detect any unexpected connections.

   - **Disclaimer**:
     - See `research-only/README.md` for specific restrictions.
     - Do not distribute or deploy these files outside the lab, as they are for educational research only.

   ## Component-Specific Security

   ### Neural Network (`src/ml/neural_network/`)
   - **Secure Data Input**:
     - Use only lab-generated data (`data/sample_traffic/sample_data.csv`) for training and inference.
     - Validate inputs to `train.py` and `inference.py` to prevent injection attacks or corrupted data.
   - **Model Security**:
     - Store trained models (`data/models/behavior_classifier.h5`) in a secure directory with restricted access.
     - Avoid sharing models outside the lab to prevent reverse-engineering.

   ### Reinforcement Learning (`src/ml/rl/`)
   - **Environment Isolation**:
     - Ensure `environment.py` simulates lab-specific conditions without accessing real system resources.
     - Validate RL actions (`agent.py`) to prevent unintended network or system interactions.
   - **Q-Table Security**:
     - Secure `data/models/q_table.npy` to prevent tampering with learned policies.

   ### Sandbox Detection (`src/analysis/sandbox_detect.c`)
   - **Safe Execution**:
     - Compile and run `sandbox_detect.c` only in a controlled lab environment.
     - Log outputs (`build/sandbox_detect.exe`) to a secure location for analysis.
     - Avoid using sandbox detection to bypass security mechanisms; it is for studying monitoring behaviors only.

   ### Network Communication (`src/network/`)
   - **TLS Configuration**:
     - Use strong TLS settings in `server.py` (e.g., TLS 1.2 or higher, secure ciphers).
     - Generate unique certificates for each lab session (`openssl req -x509 -newkey rsa:4096 -nodes -out server.crt -keyout server.key -days 365`).
   - **Client Security**:
     - Ensure `client.c` connects only to lab servers (`127.0.0.1:4444`).
     - Validate data sent/received to prevent injection or overflow vulnerabilities.

   ## Automation Scripts (`scripts/`)
   - **Secure Execution**:
     - Run `setup.sh`, `build.sh`, `run_server.sh`, and `run_tests.sh` as a non-root user to minimize privilege escalation risks.
     - Verify dependencies in `requirements.txt` come from trusted sources (e.g., PyPI).
   - **Certificate Management**:
     - Store `server.crt` and `server.key` securely and delete after experiments.
     - Use `run_server.sh` only in a controlled lab with restricted network access.

   ## Reporting Security Issues
   - If you identify vulnerabilities or security concerns in the project, report them to the lab administrator immediately.
   - Do not disclose issues publicly until they are resolved within the lab.

   ## Compliance
   - Adhere to `docs/ethics.md` for ethical guidelines.
   - Ensure all usage complies with company policies and legal regulations.

   By following these guidelines, researchers can safely use the `security-research-lab/` project to study security behaviors while minimizing risks.