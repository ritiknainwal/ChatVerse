# Hybrid AI Chatbot System

The Hybrid AI Chatbot System is an intelligent conversational application designed to answer academic, institutional, and general-purpose queries efficiently.
It follows a hybrid approach, combining rule-based logic for predefined FAQs with AI-based learning models for open-ended questions.

The system is implemented using Flask, MySQL, and Ollama (LLaMA3), enabling fast response time, offline AI inference, and persistent chat storage.


# System Architecture

User
 ↓
Flask Backend
 ↓
Rule Engine ──► FAQ Response
     │
     └──► Ollama API ──► LLaMA3 Model ──► AI Response
 ↓
MySQL Database


