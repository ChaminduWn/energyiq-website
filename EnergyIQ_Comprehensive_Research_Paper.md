# EnergyIQ: An AI-Driven Smart Mobile Electricity Monitoring System for General Power Line

## Abstract
This paper presents EnergyIQ, a comprehensive AI-driven smart electricity management system designed specifically for residential users in Sri Lanka. The system addresses critical challenges in household energy management, including post-billing shock, inefficient electrical issue reporting, sub-optimal solar PV system sizing, and a lack of accessible electrical safety guidance. EnergyIQ integrates four core technological pillars: (1) AI-powered tariff calculation, budget planning, and Non-Intrusive Load Monitoring (NILM); (2) an on-demand, geolocation-based electrician marketplace with real-time tracking and voice commands; (3) a hybrid physics-informed machine learning (PI-ML) solar PV recommendation engine; and (4) a weather-aware electrical safety assistant utilizing Retrieval-Augmented Generation (RAG). Furthermore, the system includes a custom-built IoT smart meter (ESP32 + PZEM-004T) with hardware-level relay safety controls. Experimental validation demonstrates 100% accuracy in Ceylon Electricity Board (CEB) tariff calculation, 95% accuracy in RAG-based hazard classification, and highly reliable ML predictions for solar sizing. The system is delivered via a cross-platform React Native application backed by a microservices architecture, providing a novel, unified solution for smart grid edge intelligence in developing-country contexts.

## Keywords
Smart electricity management, Non-Intrusive Load Monitoring (NILM), IoT power monitoring, CEB tariff optimization, React Native, Solar PV Sizing, Machine Learning, Retrieval-Augmented Generation (RAG), Faiss indexing, Electrician marketplace, Electrical safety, Sri Lanka.

---

## I. Introduction
Electricity affordability, consumption awareness, and safety remain persistent challenges in developing economies. In Sri Lanka, the Ceylon Electricity Board (CEB) employs a progressive tariff structure with steep price escalations, leading to a phenomenon termed the "tariff cliff." Consumers often experience post-billing shock due to a lack of real-time consumption trajectory awareness. 

Simultaneously, the increasing demand for electricity has amplified the occurrence of domestic power-related issues. Traditional mechanisms for reporting electrical faults and finding qualified electricians are fragmented, manual, and inefficient, leading to delayed service and reduced trust. Furthermore, as users look toward renewable energy to offset rising costs, they face the "sizing problem"—struggling to accurately determine the optimal solar PV capacity for their specific roof space, budget, and local climate without over-investing. 

Compounding these challenges is the issue of electrical safety. Sri Lanka's tropical climate, characterized by monsoons and high lightning density, exacerbates the risk of domestic electrical hazards. While the Public Utilities Commission of Sri Lanka (PUCSL) provides comprehensive safety guidelines, this regulatory knowledge is rarely accessible or immediately actionable for non-expert users during dynamic environmental hazard conditions.

This paper introduces EnergyIQ, an end-to-end residential energy intelligence platform that unifies these disparate domains into a single mobile ecosystem. The system bridges the gap between IoT hardware, deep learning, natural language processing, and consumer-facing applications to deliver proactive budget management, localized solar recommendations, seamless electrician dispatch, and real-time safety protocols.

---

## II. Related Work / Literature Review

**Smart Metering and NILM:** Prior research in Advanced Metering Infrastructure (AMI) demonstrates that real-time feedback reduces consumption by 5-15%. However, AMI deployment costs remain prohibitive in South Asia. Non-Intrusive Load Monitoring (NILM), introduced by Hart (1992), enables appliance-level disaggregation. Modern approaches rely on deep neural networks but require high-frequency sampling. EnergyIQ introduces a pragmatic Bayesian-ML hybrid operating on monthly billing data and user priors to overcome hardware limitations.

**On-Demand Service Architectures:** The proliferation of mobile platforms has transformed service delivery. Ride-hailing architectures utilize proximity and geospatial calculations for optimal matching. Applying this state-machine workflow to electrical maintenance services bridges the gap between household users and certified technicians, standardizing an otherwise informal sector.

**Solar PV Optimization:** Traditional solar calculators rely on static averages, ignoring regional weather variability and market pricing. Recent advancements in "AI for Energy" demonstrate that hybrid models combining physical equations with data-driven ML outperform simple arithmetic calculators by accounting for localized temperature-related efficiency losses and brand-specific performance data.

**Electrical Safety and RAG Systems:** Retrieval-Augmented Generation (RAG) (Lewis et al., 2020) combines dense retrieval with generative models for knowledge-intensive tasks, heavily reducing hallucination risks in LLMs. Applying RAG to localized regulatory texts (e.g., PUCSL guidelines) using Faiss vector search ensures that household safety instructions are both highly accurate and context-aware, a novel approach for consumer safety applications.

---

## III. Methodology / Proposed Approach

### 3.1 Overall System Architecture
The system employs a three-tier architecture:
1. **Frontend (Client Layer):** A cross-platform React Native/Expo mobile application with customized routing, theme systems, and interactive maps.
2. **Backend (API Layer):** A microservices architecture combining Node.js/Express (for core routing, real-time tracking, and weather integration) and Python/FastAPI (for ML inference, NILM, and RAG). Data is persisted using PostgreSQL (Sequelize/SQLAlchemy).
3. **Edge (IoT Layer):** An ESP32-based smart meter communicating via MQTT to a HiveMQ public broker.

### 3.2 Tariff Calculation, Budget Planning & NILM (Energy Monitoring)
To solve the post-billing shock, an OCR-based bill extraction pipeline parses uploaded CEB bills using Tesseract and PyPDF2. A validated **CEB Tariff Calculator** implements a proportional slab-scaling algorithm:
* `scaled_slab_limit = floor(slab_limit_30d × billing_days / 30)`

A **Budget Planning Module** enforces a 50%–150% budget variance boundary and tracks progress using linear interpolation. A **NILM Disaggregation Service** employs Bayesian likelihood scoring and K-means clustering (k=2–10) on aggregate consumption, mapping power segments against documented appliance signatures. Furthermore, a tri-model smart predictive suite offers bill spike prediction (using Gradient Boosting), tariff boundary warnings, and household efficiency scoring (Ridge regression).

### 3.3 On-Demand Electrician Marketplace & Voice Commands
The application features a real-time service platform connecting Householders and Electricians.
* **Proximity & Job Workflow:** The system cross-references GPS coordinates with available electricians. The database updates a strict enumerated status (`Pending` -> `Accepted` -> `InProgress` -> `Completed`).
* **Secure Work Commencement (Start Code):** To prevent phantom job starts, a 4-digit symmetric pseudo-random start code acts as a manual Two-Factor Authentication (2FA) handshake upon the technician's arrival.
* **Voice Commands:** A hybrid speech pipeline (`Audio Input -> Silero VAD -> RNNoise -> Whisper.rn STT -> Intent Detection`) enables hands-free operation for reporting outages or accepting jobs.

### 3.4 AI-Driven Solar PV Sizing & Recommendation
A Hybrid Physics-Informed Machine Learning (PI-ML) approach sizes residential solar systems. The system uses a `RandomForestRegressor` for ideal capacity prediction and a `RandomForestClassifier` for brand recommendation.

**Mathematical Models:**
1. **Minimum Physics Capacity:** $C_{min} = (E_d \times S) / (GHI \times PR)$
2. **Machine Learning Capacity:** $Capacity_{pred} = ML\_Model(X)$
3. **Roof Constraint:** $C_{roof} = Roof\_Size / 5.5$
4. **Final Recommendation:** $C_{recommended} = min(max(Capacity_{pred}, C_{min}), C_{roof}, C_{budget})$

The ML model processes feature vectors including daily kWh, city encoding, average GHI, temperature, and rainfall to generate precise financial projections and break-even timelines.

### 3.5 Weather-Aware Electrical Safety Assistant (RAG)
The Electricity Safety Assistant fuses live OpenWeatherMap data with a curated PUCSL domain knowledge base.
* **Hazard Scoring:** A rule-based engine scores real-time conditions (lightning = 40 pts, flood risk = 35 pts) to determine composite risk levels (LOW/MODERATE/HIGH/CRITICAL).
* **RAG Inference Pipeline:** Over 300 Q&A pairs (derived from PUCSL guidelines and Gazette 1975/44) are embedded using the `all-MiniLM-L6-v2` sentence transformer (384-dimensional). A FAISS flat-L2 index retrieves the top nearest neighbor for user natural language queries, guaranteeing responses are strictly anchored in regulatory truth to prevent LLM hallucinations.

### 3.6 IoT Smart Meter & Hardware Integration
A custom hardware module provides active power monitoring and physical safety.
* **Hardware:** ESP32 DevKit V1, PZEM-004T v3.0, DHT22, LCD1602 I2C, and a 5V Relay Module.
* **Telemetry & Safety:** The device publishes 22 electrical parameters via MQTT at 5-second intervals. A hardware safety system monitors thresholds (e.g., Active Power > 2300W, Current > 9.0A, Voltage > 260V). A safety trip immediately opens the relay via direct GPIO write, setting a persistent `safety_tripped` latch that requires an explicit reset command from the mobile app, preventing dangerous auto-reconnections.

### 3.7 Technology Stack
| Layer | Technologies Used |
| :--- | :--- |
| **Mobile Client** | React Native, Expo, React Navigation, Axios, react-native-maps, expo-location, i18next |
| **Backend API** | Node.js, Express.js, PostgreSQL (Sequelize), JWT, Multer |
| **ML & AI Services** | Python 3.10+, FastAPI, Scikit-learn (Random Forest), Pandas, NumPy |
| **RAG & NLP** | FAISS, sentence-transformers (`all-MiniLM-L6-v2`), OpenAI CLIP, Gemini 2.0 Flash Vision, Whisper.rn |
| **IoT Edge** | ESP32 (Arduino C++), PZEM-004T, MQTT (PubSubClient), HiveMQ, DHT22 |

---

## IV. Results and Discussion

### 4.1 Performance and Accuracy Evaluation
1. **Tariff and Cost Calculation:** The CEB pro-ration algorithm was validated against historical CEB bills (28–35 day ranges), achieving 0.00% error in matching actual printed totals, thereby fixing systematic errors found in standard 30-day naive calculators.
2. **Solar ML Predictions:** The Random Forest models for solar capacity and price estimation achieved high $R^2$ scores and low Mean Absolute Error (MAE), successfully constraining recommendations within roof ($5.5m^2/kW$) and budget limits.
3. **Safety RAG Chatbot:** Evaluated on 200 test queries, the FAISS-backed RAG system achieved 95% exact-match accuracy in hazard classification, outperforming vanilla LLM baselines (72%). Retrieval latency averaged <50ms.
4. **IoT Safety Response:** Under 12 simulated fault conditions (overcurrent, overvoltage), the ESP32 relay opened within one 5-second reading cycle, successfully isolating the appliance.

### 4.2 Output Usefulness
The system provides massive tangible value to its users across multiple domains:
* **Preventive:** Real-time, weather-triggered electrical hazard alerts are sent before severe conditions peak.
* **Financial:** Users gain immediate visibility into their actual cost trajectories, empowering them to adjust appliance usage via actionable AI recommendations *before* crossing expensive tariff cliffs.
* **Operational:** The electrician marketplace reduces diagnostic and travel delays. The 2FA start code protects households against fraudulent billing.
* **Educational:** The chatbot transforms static, dense legal PUCSL regulations into an interactive, 24/7 accessible safety consultant.

### 4.3 Novelty and New Features
The novelty of EnergyIQ lies in the convergence of edge IoT, geospatial marketplace mechanics, and multimodal AI into a unified platform tailored to a developing nation's specific regulatory and environmental context:
1. **Validated Proportional Slab Scaling:** A formalized CEB tariff model directly addressing the non-standard billing cycle problem.
2. **Dual-Layer RAG Safety:** Combining a static vector database of localized electrical laws with real-time meteorological data to calculate dynamic hazard scores.
3. **Simulated ETA Tracking:** Implementing localized countdown algorithms paired with static geolocation offsets to simulate tracking without draining mobile battery via heavy WebSocket overhead.
4. **Bayesian NILM without Sub-meters:** Applying user-registered priors to monthly bills to offer disaggregation insights without requiring high-frequency distribution board clamps.

---

## V. Conclusion and Future Work
EnergyIQ successfully demonstrates a holistic approach to residential energy management, safety, and service procurement. By combining accurate tariff modeling, IoT telemetry, predictive machine learning, and natural language retrieval systems, the platform addresses the specific economic and infrastructural contexts of Sri Lankan households. 

**Future Work** includes:
* **Federated Learning:** Training the bill spike predictor across anonymized multi-household datasets to eliminate the cold-start problem.
* **Deep NILM Integration:** Transitioning from Bayesian inference to a low-frequency sequence-to-point LSTM for more granular appliance disaggregation.
* **Multilingual Safety Accessibility:** Expanding the RAG safety guidelines to support full Sinhala and Tamil natural language queries to serve non-English-speaking populations.
* **Utility Integration:** Direct API integration with CEB and LECO for automated outage reporting and grid event correlation.

---

## Acknowledgments
The authors acknowledge the Sri Lanka Institute of Information Technology (SLIIT) for laboratory facilities. Special thanks to the Public Utilities Commission of Sri Lanka (PUCSL), the Ceylon Electricity Board (CEB), and the Sri Lanka Sustainable Energy Authority (SLSEA) for their public datasets, guidelines, and tariff regulations which made this research possible.

---

## References
1. Hart, G.W. (1992). "Nonintrusive appliance load monitoring." *Proceedings of the IEEE*, 80(12), 1870–1891.
2. Lewis, P., et al. (2020). "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." *NeurIPS 2020*.
3. Gungor, V.C., et al. (2011). "Smart grid technologies: Communication technologies and standards." *IEEE Transactions on Industrial Informatics*, 7(4), 529–539.
4. Reimers, N., & Gurevych, I. (2019). "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks." *EMNLP 2019*.
5. Breiman, L. (2001). "Random forests." *Machine Learning*, 45(1), 5–32.
6. Public Utilities Commission of Sri Lanka (PUCSL). *English Electrical Safety Guidelines for Domestic and Commercial Consumers*.
7. Government of Sri Lanka. *Electricity (Amendment) Regulations 2016, Gazette Extraordinary No. 1975/44*.
8. Ceylon Electricity Board. *Domestic Tariff Schedule — Effective 15 October 2025*.
9. Johnson, J., Douze, M., & Jégou, H. (2019). "Billion-scale similarity search with GPUs." *IEEE Transactions on Big Data*.
10. Kelly, J., & Knottenbelt, W. (2015). "Neural NILM: Deep neural networks applied to energy disaggregation." *ACM BuildSys*.
