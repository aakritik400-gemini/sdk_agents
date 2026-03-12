# app/llm/llm_provider.py

import os
import logging
from typing import Optional
from groq import Groq
from openai import OpenAI
import google.generativeai as genai

logger = logging.getLogger(__name__)


class LLMProvider:

    def __init__(self):

        # Priority order
        self.providers = ["openai", "gemini", "groq"]
        # print("Current Working Directory:", os.getcwd())
        print("GROQ KEY:", os.getenv("GROQ_API_KEY"))
        print("OPENAI KEY:", os.getenv("OPENAI_API_KEY"))
        print("GEMINI KEY:", os.getenv("GEMINI_API_KEY"))
        self.openai: Optional[OpenAI] = None
        self.groq: Optional[Groq] = None
        self.gemini_model: Optional[genai.GenerativeModel] = None

        # ── OpenAI ─────────────────────────────
        openai_key = os.getenv("OPENAI_API_KEY")

        if openai_key and openai_key.strip():
            try:
                self.openai = OpenAI(api_key=openai_key)
                logger.info("OpenAI provider initialized")
            except Exception as e:
                logger.error(f"OpenAI init failed: {e}")

        # ── Gemini ─────────────────────────────
        gemini_key = os.getenv("GEMINI_API_KEY")

        if gemini_key and gemini_key.strip():
            try:
                genai.configure(api_key=gemini_key)
                self.gemini_model = genai.GenerativeModel("gemini-1.5-pro")
                logger.info("Gemini provider initialized")
            except Exception as e:
                logger.error(f"Gemini init failed: {e}")

        # ── Groq ───────────────────────────────
        groq_key = os.getenv("GROQ_API_KEY")

        if groq_key and groq_key.strip():
            try:
                self.groq = Groq(api_key=groq_key)
                logger.info("Groq provider initialized")
            except Exception as e:
                logger.error(f"Groq init failed: {e}")

        logger.info("LLM Router Ready")


    def ask(self, question: str) -> str:

        for provider in self.providers:

            try:

                logger.info(f"Trying provider: {provider}")

                # ── OpenAI ─────────────────────
                if provider == "openai" and self.openai:

                    response = self.openai.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[{"role": "user", "content": question}],
                        temperature=0.7,
                        max_tokens=2000,
                    )

                    return response.choices[0].message.content


                # ── Gemini ─────────────────────
                if provider == "gemini" and self.gemini_model:

                    response = self.gemini_model.generate_content(question)

                    return response.text


                # ── Groq ───────────────────────
                if provider == "groq" and self.groq:

                    response = self.groq.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[{"role": "user", "content": question}],
                        temperature=0.7,
                        max_tokens=2000,
                    )

                    return response.choices[0].message.content


            except Exception as e:

                logger.error(f"{provider} failed: {e}")

        logger.critical("All AI providers failed")

        return "All AI providers failed"