"""
gemini_ai_engine.py
-------------------
100% CSV-Free Generative AI Recommendation Engine powered by Google Gemini 2.5 Flash.

Architecture & Syllabus Alignment:
- Real Generative AI Model: Google Gemini 2.5 Flash (`gemini-2.5-flash`) via `google-genai` SDK
- Zero CSV Limitation: Dynamically recommends ANY real-world PC part or Indian-market laptop
  in ₹ INR based on natural language + structured constraints, with live follow-up AI chat.
- Python Unit 1-4: Typed constants, Dicts/Lists, Modular functions & lambdas, OOP Result Models.
"""

import os
import json
import re
from typing import Dict, Any, List, Optional

# ==============================================================================
# UNIT 1: CONSTANTS & CONFIGURATION
# ==============================================================================
GEMINI_MODEL_NAME: str = "gemini-3.1-flash-lite"
FALLBACK_MODELS: List[str] = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.8-flash",
    "gemini-3.7-flash",
    "gemini-3.6-flash",
]
CONFIG_FILENAME: str = "ai_config.json"

# ==============================================================================
# UNIT 3: HELPER LAMBDAS FOR RETAIL LINKS & CURRENCY
# ==============================================================================
format_inr = lambda amount: f"₹{int(round(float(amount))):,}"
make_amazon_url = lambda query: f"https://www.amazon.in/s?k={str(query).strip().replace(' ', '+')}"
make_flipkart_url = lambda query: f"https://www.flipkart.com/search?q={str(query).strip().replace(' ', '+')}"


# ==============================================================================
# UNIT 4: OBJECT-ORIENTED MODELS FOR AI-GENERATED HARDWARE
# ==============================================================================
class AIHardwareItem:
    """Base OOP class representing any AI-recommended hardware item (Encapsulation)."""

    def __init__(self, category: str, name: str, brand: str, price_inr: float,
                 specs: str, why_chosen: str, search_query: str = ""):
        self.category = str(category)
        self.name = str(name)
        self.brand = str(brand)
        self.__price_inr = float(price_inr)  # Private attribute (Encapsulation)
        self.specs = str(specs)
        self.why_chosen = str(why_chosen)
        q = search_query or f"{brand} {name}"
        self.buy_link_amazon = make_amazon_url(q)
        self.buy_link_flipkart = make_flipkart_url(q)

    def get_price(self) -> float:
        return self.__price_inr

    def get_display_info(self) -> str:
        return f"[{self.category}] {self.name} — {self.specs} ({format_inr(self.__price_inr)})"


class AILaptopItem(AIHardwareItem):
    """Derived OOP class for AI-recommended laptops (Inheritance & Polymorphism)."""

    def __init__(self, data: Dict[str, Any]):
        name = data.get("name", "Recommended Laptop")
        brand = data.get("brand", "Unknown")
        price_inr = float(data.get("price_inr", 0))
        specs = (
            f"{data.get('cpu', '')} · {data.get('gpu_and_tgp', '')} · "
            f"{data.get('ram', '')} · {data.get('storage', '')}"
        )
        super().__init__(
            category=data.get("rank_badge", "AI Pick"),
            name=name,
            brand=brand,
            price_inr=price_inr,
            specs=specs,
            why_chosen=data.get("why_chosen", ""),
            search_query=data.get("search_query", f"{name} laptop")
        )
        self.rank_badge = str(data.get("rank_badge", "AI Recommended"))
        self.cpu = str(data.get("cpu", "N/A"))
        self.gpu_and_tgp = str(data.get("gpu_and_tgp", "Integrated"))
        self.ram = str(data.get("ram", "16GB"))
        self.storage = str(data.get("storage", "512GB NVMe SSD"))
        self.display_size = str(data.get("display_size", "15.6\""))
        self.display_type = str(data.get("display_type", "IPS"))
        self.display_resolution = str(data.get("display_resolution", "FHD (1920x1080)"))
        self.refresh_rate_hz = str(data.get("refresh_rate_hz", "144Hz"))
        self.srgb_percent = str(data.get("srgb_percent", "100% sRGB"))
        self.color_gamut = str(data.get("color_gamut", "100% sRGB"))
        self.brightness_nits = str(data.get("brightness_nits", "300 nits"))
        self.battery_wh = str(data.get("battery_wh", "60Wh"))
        self.weight_kg = str(data.get("weight_kg", "2.1 kg"))
        self.pros = list(data.get("pros", []))
        self.cons = list(data.get("cons", []))

    def get_display_info(self) -> str:
        return (
            f"{self.display_size} {self.display_resolution} {self.display_type} "
            f"{self.refresh_rate_hz} · {self.srgb_percent} ({self.color_gamut}) · {self.brightness_nits}"
        )


# ==============================================================================
# MAIN GOOGLE GEMINI 2.5 FLASH AI ENGINE (ZERO CSV FILES)
# ==============================================================================
class GeminiHardwareAI:
    """
    Real Generative AI Hardware Recommendation & Interactive Chat Engine
    powered exclusively by Google Gemini 2.5 Flash (no CSV datasets used).
    """

    def __init__(self, project_root: Optional[str] = None, api_key: Optional[str] = None):
        self.project_root = project_root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.config_path = os.path.join(self.project_root, CONFIG_FILENAME)
        self.model_name = GEMINI_MODEL_NAME
        self.api_key: str = api_key or self.load_saved_api_key()
        self.chat_history: List[Dict[str, str]] = []
        self.last_context_json: str = ""

    def load_saved_api_key(self) -> str:
        """Loads Gemini API key from environment variable or local ai_config.json."""
        env_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if env_key and env_key.strip():
            return env_key.strip()
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    cfg = json.load(f)
                    return str(cfg.get("gemini_api_key", "")).strip()
            except Exception:
                return ""
        return ""

    def save_api_key(self, api_key: str) -> None:
        """Persists Gemini API key locally in ai_config.json so the user only enters it once."""
        self.api_key = api_key.strip()
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump({"gemini_api_key": self.api_key, "model": self.model_name}, f, indent=2)

    def has_api_key(self) -> bool:
        return bool(self.api_key and len(self.api_key.strip()) > 10)

    def _get_client(self):
        if not self.has_api_key():
            raise ValueError(
                "Google Gemini API key is not configured yet.\n"
                "Click 'Get Free API Key' (aistudio.google.com/apikey), paste it in the top bar, and click Save."
            )
        from google import genai
        return genai.Client(api_key=self.api_key)

    def _generate_with_fallback(self, contents: str, config=None):
        """Calls Gemini with automatic model fallback if a model alias is deprecated (404)."""
        client = self._get_client()
        candidates = [self.model_name] + [m for m in FALLBACK_MODELS if m != self.model_name]
        last_err = None

        for model_id in candidates:
            try:
                kwargs = {"model": model_id, "contents": contents}
                if config is not None:
                    kwargs["config"] = config
                resp = client.models.generate_content(**kwargs)
                self.model_name = model_id
                return resp
            except Exception as exc:
                last_err = exc
                err_s = str(exc)
                if any(tok in err_s for tok in ("404", "NOT_FOUND", "503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED")):
                    continue
                raise

        # Final dynamic discovery fallback via client.models.list()
        try:
            for m in client.models.list():
                name = getattr(m, "name", "")
                short = name.replace("models/", "")
                if "gemini" in short and "flash" in short and "embedding" not in short:
                    try:
                        kwargs = {"model": short, "contents": contents}
                        if config is not None:
                            kwargs["config"] = config
                        resp = client.models.generate_content(**kwargs)
                        self.model_name = short
                        return resp
                    except Exception:
                        continue
        except Exception:
            pass
        raise last_err

    def test_connection(self) -> str:
        """Tests that the Gemini API key works live with minimal latency."""
        from google.genai import types
        resp = self._generate_with_fallback(
            contents="ping",
            config=types.GenerateContentConfig(max_output_tokens=5)
        )
        return f"Connected! ({self.model_name})"

    @staticmethod
    def _extract_json(raw_text: str) -> Dict[str, Any]:
        """Safely parses JSON output from Gemini (strips any accidental markdown fences)."""
        text = (raw_text or "").strip()
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1:
            text = text[start:end + 1]
        return json.loads(text)

    # --------------------------------------------------------------------------
    # 1. AI DESKTOP PC BUILD RECOMMENDER (100% Gemini 2.5 Flash, Zero CSV)
    # --------------------------------------------------------------------------
    def recommend_pc_build(
        self,
        budget_inr: float,
        workload: str,
        resolution: str = "1440p",
        cpu_brand: str = "Any",
        gpu_brand: str = "Any",
        include_monitor: bool = False,
        include_keyboard: bool = False,
        include_mouse: bool = False,
        custom_notes: str = ""
    ) -> Dict[str, Any]:
        client = self._get_client()
        from google.genai import types

        peripherals_req = []
        if include_monitor:
            peripherals_req.append("Monitor (matching target resolution & workload)")
        if include_keyboard:
            peripherals_req.append("Keyboard (Mechanical or suitable for workload)")
        if include_mouse:
            peripherals_req.append("Mouse (appropriate DPI & ergonomics)")
        peri_str = ", ".join(peripherals_req) if peripherals_req else "None (Desktop tower only)"

        prompt = f"""
You are AI SmartBuild, an expert Indian PC Hardware Architect.
Design a REAL, 100% compatible Desktop PC build for the Indian retail market (strictly in ₹ INR — realistic current Amazon India / Flipkart / MDComputers prices).
Do NOT use placeholder parts. Recommend real, widely available parts.

USER REQUIREMENTS:
- Total Budget: ₹{int(budget_inr):,} INR (keep total cost close to or slightly under this budget)
- Primary Workload: {workload}
- Target Resolution: {resolution}
- CPU Brand Preference: {cpu_brand}
- GPU Brand Preference: {gpu_brand}
- Optional Peripherals to Include: {peri_str}
- User Custom Notes: {custom_notes.strip() or 'None'}

STRICT ENGINEERING CONSTRAINTS YOU MUST SATISFY:
1. CPU Socket MUST exactly match Motherboard Socket (e.g., AM5 with AM5, AM4 with AM4, LGA1700 with LGA1700).
2. Motherboard RAM type (DDR4 vs DDR5) MUST exactly match RAM kit type.
3. PSU Wattage MUST be >= (Estimated Peak Wattage * 1.25) for safe transient headroom.
4. For budget Office builds under ₹45,000, use a CPU with integrated graphics (iGPU) and skip discrete GPU to maximize value.
5. Include CPU, GPU (or Integrated Graphics at ₹0), Motherboard, RAM, NVMe SSD, PSU, Cabinet — PLUS any requested Peripherals.

Return ONLY valid JSON matching this EXACT structure:
{{
  "build_title": "Short catchy build name (e.g., Sweet Spot 1440p Gaming & AI Rig)",
  "ai_summary": "2-3 friendly, easy-to-understand sentences explaining why this build is ideal for the user.",
  "estimated_wattage_w": 380,
  "psu_wattage_w": 650,
  "performance_scores": {{
    "Gaming": 88,
    "Machine Learning / AI": 84,
    "Content Creation / Productivity": 86
  }},
  "compatibility_checks": [
    "[PASSED] Socket Match: CPU and Motherboard both use AM5",
    "[PASSED] Memory Match: DDR5 RAM matches Motherboard slots",
    "[PASSED] Power Headroom: 650W PSU provides >25% safety margin over 380W peak draw"
  ],
  "reasoning_steps": [
    "Step 1: Analyzed ₹{int(budget_inr):,} budget for {workload} at {resolution}.",
    "Step 2: ...",
    "Step 3: ...",
    "Step 4: ..."
  ],
  "components": [
    {{
      "category": "Processor (CPU)",
      "name": "Exact real product model name",
      "brand": "Brand name",
      "price_inr": 18500,
      "specs": "Concise key specs (e.g., 6C/12T · AM5 · 5.1 GHz Boost · 65W TDP)",
      "why_chosen": "Short plain-English reason why Gemini chose this part",
      "search_query": "Exact Amazon/Flipkart search keywords"
    }}
  ]
}}
"""
        response = self._generate_with_fallback(
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.35
            )
        )

        data = self._extract_json(response.text)
        components: List[AIHardwareItem] = []
        for item in data.get("components", []):
            components.append(AIHardwareItem(
                category=item.get("category", "Component"),
                name=item.get("name", "Unknown Part"),
                brand=item.get("brand", ""),
                price_inr=float(item.get("price_inr", 0)),
                specs=item.get("specs", ""),
                why_chosen=item.get("why_chosen", ""),
                search_query=item.get("search_query", item.get("name", ""))
            ))

        total_cost_inr = sum(c.get_price() for c in components)
        result = {
            "mode": "PC",
            "model_used": self.model_name,
            "build_title": data.get("build_title", "Gemini AI Custom PC Build"),
            "ai_summary": data.get("ai_summary", ""),
            "total_cost_inr": total_cost_inr,
            "budget_inr": float(budget_inr),
            "estimated_wattage_w": int(data.get("estimated_wattage_w", 350)),
            "psu_wattage_w": int(data.get("psu_wattage_w", 650)),
            "performance_scores": data.get("performance_scores", {"Gaming": 80, "Machine Learning / AI": 75, "Content Creation / Productivity": 80}),
            "compatibility_checks": data.get("compatibility_checks", []),
            "reasoning_steps": data.get("reasoning_steps", []),
            "components": components,
            "raw_json": data
        }

        # Reset chat context for fresh follow-up Q&A on this build
        self.last_context_json = json.dumps(data, indent=2)
        self.chat_history = []
        return result

    # --------------------------------------------------------------------------
    # 2. AI LAPTOP FINDER & COMPARISON (100% Gemini 2.5 Flash, Zero CSV)
    # --------------------------------------------------------------------------
    def recommend_laptops(
        self,
        budget_inr: float,
        workload: str,
        brand_pref: str = "Any",
        panel_type: str = "Any",
        srgb_pref: str = "0% sRGB (Any)",
        min_refresh_hz: str = "Any",
        resolution_pref: str = "Any",
        screen_size_pref: str = "Any",
        custom_notes: str = ""
    ) -> Dict[str, Any]:
        client = self._get_client()
        from google.genai import types

        prompt = f"""
You are AI SmartBuild, an expert Indian Laptop Hardware Advisor.
Recommend the TOP 3 REAL laptops available in India (strictly in ₹ INR — realistic Amazon India / Flipkart pricing) that best match the user's requirements.
Do NOT invent fake models. Give real laptops with accurate CPU, GPU (including exact TGP wattage if dedicated), RAM, SSD, Display Panel Type, Resolution, Refresh Rate, sRGB % / Color Gamut, Brightness (nits), Battery (Wh), and Weight (kg).

USER REQUIREMENTS:
- Max Budget: ₹{int(budget_inr):,} INR
- Primary Usage / Workload: {workload}
- Brand Preference: {brand_pref}
- Display Panel Type Preference: {panel_type}
- Color Accuracy / sRGB Percentage Preference: {srgb_pref}
- Minimum Refresh Rate: {min_refresh_hz}
- Display Resolution Preference: {resolution_pref}
- Screen Size Preference: {screen_size_pref}
- User Custom Notes: {custom_notes.strip() or 'None'}

Note: If a strict combination (e.g., Mini-LED 240Hz under ₹50,000) does not exist in reality, pick the closest real laptops in budget and clearly explain the trade-off in `reasoning_steps` and `ai_summary`.

Return ONLY valid JSON matching this EXACT structure:
{{
  "ai_summary": "2-3 friendly, clear sentences summarizing the best laptops for this user and key differences.",
  "winner_verdict": "One clear recommendation sentence (e.g., Pick #1 for best overall value, #2 for superior OLED display, #3 to save budget).",
  "reasoning_steps": [
    "Step 1: Analyzed ₹{int(budget_inr):,} laptop market in India for {workload}.",
    "Step 2: Applied display constraints ({panel_type}, {srgb_pref}, {min_refresh_hz}, {resolution_pref}).",
    "Step 3: Compared real GPU TGP, thermals, sRGB color accuracy, and battery life."
  ],
  "laptops": [
    {{
      "rank_badge": "#1 Best Overall Pick",
      "name": "Exact real laptop model name",
      "brand": "Brand",
      "price_inr": 74990,
      "cpu": "Exact CPU model with core/thread count",
      "gpu_and_tgp": "Exact GPU + VRAM + TGP wattage (or Integrated GPU)",
      "ram": "16GB DDR5",
      "storage": "512GB NVMe Gen4 SSD",
      "display_size": "15.6\\"",
      "display_type": "Fast IPS / OLED / AMOLED / Mini-LED / QLED / Liquid Retina",
      "display_resolution": "FHD (1920x1080) / 2.8K (2880x1800) / QHD+",
      "refresh_rate_hz": "144Hz",
      "srgb_percent": "100% sRGB",
      "color_gamut": "100% sRGB / 100% DCI-P3 / 45% NTSC (62.3% sRGB)",
      "brightness_nits": "300 nits",
      "battery_wh": "60Wh",
      "weight_kg": "2.3 kg",
      "why_chosen": "1-sentence beginner-friendly explanation of why this laptop stands out",
      "pros": ["Pro 1", "Pro 2"],
      "cons": ["Con 1"],
      "search_query": "Exact Amazon/Flipkart search keywords"
    }}
  ]
}}
"""
        response = self._generate_with_fallback(
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.35
            )
        )

        data = self._extract_json(response.text)
        laptops = [AILaptopItem(item) for item in data.get("laptops", [])[:3]]

        result = {
            "mode": "LAPTOP",
            "model_used": self.model_name,
            "budget_inr": float(budget_inr),
            "ai_summary": data.get("ai_summary", ""),
            "winner_verdict": data.get("winner_verdict", ""),
            "reasoning_steps": data.get("reasoning_steps", []),
            "laptops": laptops,
            "raw_json": data
        }

        self.last_context_json = json.dumps(data, indent=2)
        self.chat_history = []
        return result

    # --------------------------------------------------------------------------
    # 3. INTERACTIVE LIVE AI FOLLOW-UP CHAT (Context-Aware Gemini 2.5 Flash)
    # --------------------------------------------------------------------------
    def ask_followup(self, user_question: str) -> str:
        """Answers any follow-up question from the user/teacher about the current AI recommendation."""
        client = self._get_client()

        history_text = ""
        for msg in self.chat_history[-6:]:
            role = "User" if msg["role"] == "user" else "AI SmartBuild"
            history_text += f"{role}: {msg['text']}\n"

        prompt = f"""
You are AI SmartBuild, a friendly, helpful PC & Laptop Hardware AI Assistant for Indian students and buyers (always quote prices in ₹ INR).
Keep answers clear, structured, beginner-friendly, and concise (bullet points where helpful).

CURRENT AI RECOMMENDATION CONTEXT (JSON):
{self.last_context_json or 'No build generated yet.'}

RECENT CHAT HISTORY:
{history_text or 'None'}

USER QUESTION:
{user_question}
"""
        response = self._generate_with_fallback(contents=prompt)
        reply = (response.text or "I could not generate a response. Please try again.").strip()
        self.chat_history.append({"role": "user", "text": user_question})
        self.chat_history.append({"role": "ai", "text": reply})
        return reply
