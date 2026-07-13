# Multi-Modal Chatbot Architecture

## Project Flow

```
                User
                  │
                  ▼
          Multi-Modal Chatbot
                  │
      ┌───────────┼───────────┐
      │           │           │
      ▼           ▼           ▼
 Text Chat   Image Analysis   Image Generation
      │           │           │
      ▼           ▼           ▼
 Gemini AI   Gemini Vision   (To be Integrated)
      │
      ▼
 Formatted Response
```

## Folder Structure

```
Task2_Multimodal_Chatbot/
│
├── chatbot/
├── config/
├── generated_images/
├── input_images/
├── models/
├── prompts/
├── tests/
├── utils/
├── main.py
├── requirements.txt
├── README.md
└── ARCHITECTURE.md
```

## Components

- chatbot → Controls application flow.
- models → AI models for text, vision, and image generation.
- utils → Logging, validation, image loading, file handling.
- config → API key and model settings.
- tests → Test scripts.
- prompts → Prompt templates.