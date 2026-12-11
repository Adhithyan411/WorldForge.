# WorldForge — Action-Conditioned Generative World Model Simulator

> **Project Type:** Internship Project — Generative AI / Embodied AI  
> **Development Status:** Initial setup — configuring the project structure and development environment.

---

## 1. Project Overview

**WorldForge** is an action-conditioned generative world model simulator designed to generate future visual frames in response to user actions. Starting from an initial environment image supplied by the user, the simulator aims to let users interactively navigate and manipulate the visual scene using actions such as **moving forward**, **turning left**, and **picking up objects**.

> [!NOTE]
> This repository is currently in the initial setup phase. Sections below describing the simulation workflow, features, technology stack, and architecture reflect the **planned design** unless explicitly noted as implemented.

---

## 2. Problem Statement

Building interactive virtual environments typically requires manually authored 3D assets, physics engines, and rigid scene graphs. Meanwhile, standard generative image and video models produce visually rich outputs without exposing interactive, step-by-step action control or preserving geometric and object consistency across consecutive user inputs.

WorldForge addresses this gap by exploring how an action-conditioned generative world model can:
- Translate user actions directly into plausible visual state transitions from a single starting image.
- Preserve spatial layout, object permanence, and perspective consistency across generated frames.
- Serve as a lightweight interactive testbed for generative simulation and embodied AI workflows.

---

## 3. Project Objectives

- **Action-Conditioned Frame Generation:** Generate future visual frames conditioned on discrete user actions (e.g., movement and object interaction).
- **Spatial Consistency:** Maintain visual and geometric coherence between consecutive generated frames as the simulated state evolves.
- **Interactive Simulation:** Provide a responsive client-server loop so users can seed an environment and step through actions interactively.
- **Generative & Embodied AI Exploration:** Evaluate model conditioning strategies, frame-to-frame consistency, and real-time streaming trade-offs for embodied AI applications.

---

## 4. How the Simulator Works *(Planned)*

Once implemented, a simulation session is planned to follow this closed-loop workflow:

1. **Initialize World State:** The user uploads or selects an initial environment image through the web interface.
2. **Select an Action:** The user triggers an action (such as moving forward, turning left, or picking up an object).
3. **Generate Next Frame(s):** The backend receives the action along with the current visual state/history and runs the PyTorch + Diffusers generation pipeline to predict the resulting frame(s) while preserving spatial consistency.
4. **Post-Process & Stream:** OpenCV handles frame preprocessing and post-processing, and updated frames are streamed back to the browser over WebRTC (coordinated via FastAPI).
5. **Iterate:** The newly generated frame becomes the visual context for subsequent actions, enabling continuous interactive exploration.

---

## 5. Core Features

### Currently Implemented
- Repository initialization (`.git`).
- Placeholder landing page (`index.html`).
- Project documentation (`README.md`).

### Planned Features
- **Initial Environment Seeding:** Upload or load a starting RGB image to initialize a simulation episode.
- **Action-Conditioned Control:** Support interactive user actions including navigation (e.g., *move forward*, *turn left*) and object interaction (e.g., *pick up object*).
- **Spatially Consistent Frame Synthesis:** Condition diffusion-based generation on prior frame context and action signals to maintain scene continuity across steps.
- **Low-Latency Visual Streaming:** Stream generated frames from the inference backend to the frontend via WebRTC.
- **Interactive Web Interface:** React + TypeScript simulator UI displaying the live viewport, action controls, and session controls.

---

## 6. Planned Technology Stack

| Layer | Planned Technology | Intended Role |
| :--- | :--- | :--- |
| **Core Language** | Python | Backend services, model inference, and image processing |
| **Deep Learning** | PyTorch | Tensor computation and generative model execution |
| **Generative Modeling** | Hugging Face Diffusers | Diffusion pipeline integration and action-conditioned frame generation |
| **Computer Vision** | OpenCV | Image preprocessing, frame manipulation, and format conversion |
| **Backend API** | FastAPI | REST/signaling endpoints, session management, and orchestration |
| **Real-Time Media** | WebRTC | Low-latency video frame streaming between backend and browser |
| **Frontend UI** | React & TypeScript | Interactive simulator interface and user action controls |

*Note: Dependency manifests and runtime environments for these technologies have not been added to the repository yet.*

---

## 7. System Architecture *(High-Level Planned Design)*

```mermaid
flowchart LR
    User["User (Browser)"] --> UI["React + TypeScript Client"]
    UI -- "Actions & Session Requests" --> API["FastAPI Backend"]
    API -- "WebRTC Signaling & Frame Stream" --> UI
    API --> Engine["World Model Engine\n(PyTorch + Hugging Face Diffusers)"]
    Engine <--> CV["Frame Processing\n(OpenCV)"]
    Engine -- "State / Context Buffer" --> Engine
```

### Planned Component Responsibilities
- **Frontend (`React` + `TypeScript`):** Captures the initial environment image, dispatches user actions, manages WebRTC peer connection state, and renders incoming simulation frames.
- **API & Signaling Layer (`FastAPI`):** Exposes endpoints for session initialization, action dispatch, and WebRTC signaling, coordinating requests to the model worker.
- **World Model Engine (`PyTorch` + `Hugging Face Diffusers`):** Maintains recent visual state/context and executes action-conditioned future frame generation.
- **Vision Pipeline (`OpenCV`):** Resizes, normalizes, and encodes/decodes frames between the model pipeline and the WebRTC media stream.

---

## 8. Four-Week Development Roadmap *(Planned)*

### Week 1 — Environment Setup & Architecture Baseline
- Finalize repository layout (`backend/`, `frontend/`, environment configs, and dependency management).
- Set up Python, PyTorch, Hugging Face Diffusers, OpenCV, and FastAPI development environments, plus the React + TypeScript scaffold.
- Define the action schema (e.g., move forward, turn left, pick up object) and select/benchmark candidate diffusion backbones for frame conditioning.

### Week 2 — Action-Conditioned Frame Generation Prototype
- Implement the core Python frame-generation pipeline using PyTorch, Diffusers, and OpenCV.
- Prototype action conditioning and frame-history context mechanisms to maintain spatial consistency across multi-step rollouts.
- Validate multi-step generation behavior offline on sample initial environment images.

### Week 3 — Backend Streaming & Interactive Frontend
- Build FastAPI endpoints for session initialization, action input, and WebRTC signaling.
- Integrate WebRTC video streaming from the Python backend to the browser.
- Implement the React + TypeScript simulator UI with initial image upload, interactive action controls, and live frame viewport.

### Week 4 — Integration, Consistency Tuning & Evaluation
- Connect the end-to-end interactive loop and optimize frame latency and buffering.
- Test and refine spatial consistency across longer action sequences (navigation + object interaction).
- Document setup instructions, usage guide, architectural trade-offs, and internship demo results.

---

## 9. Current Development Status

**Status:** Setting up the initial project structure and development environment.

### What Exists Today
- `README.md` — Project documentation and development plan.
- `index.html` — Minimal static placeholder page (`WorldForge — Project initialized. Ready to start building!`).

### Not Yet Implemented
- Python backend, FastAPI service, and WebRTC streaming server.
- PyTorch / Hugging Face Diffusers world model pipeline and OpenCV frame processing.
- React + TypeScript frontend application.
- Dependency manifests (`requirements.txt` / `pyproject.toml`, `package.json`), tests, and build configurations.
