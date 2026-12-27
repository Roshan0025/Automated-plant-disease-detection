"""
Agronomist Knowledge Base for PlantVillage Disease Classes.
Maps raw dataset class labels (both emmarex/plantdisease 15-class and full 38-class naming)
to human-readable names, severity levels, causes, and actionable farmer recommendations.
"""

DISEASE_KNOWLEDGE = {
    "pepper_bell_bacterial_spot": {
        "crop": "Bell Pepper",
        "disease": "Bacterial Spot",
        "severity": "High",
        "cause": "Bacterium Xanthomonas campestris pv. vesicatoria, spread by splashing rain and infected seeds.",
        "action": "Apply copper-based bactericides (e.g., Copper Hydroxide) combined with Mancozeb every 7–10 days. Remove severely infected leaves immediately.",
        "prevention": "Use certified disease-free seeds, avoid overhead watering, and rotate away from solanaceous crops for 2–3 years."
    },
    "pepper_bell_healthy": {
        "crop": "Bell Pepper",
        "disease": "Healthy Leaf",
        "severity": "None",
        "cause": "No disease detected.",
        "action": "No chemical treatment needed. Maintain balanced fertilization and consistent drip irrigation.",
        "prevention": "Scout leaves weekly for early spots or aphids and maintain good airflow between plants."
    },
    "potato_early_blight": {
        "crop": "Potato",
        "disease": "Early Blight",
        "severity": "Moderate-High",
        "cause": "Fungus Alternaria solani, thriving in warm temperatures with alternating wet and dry periods.",
        "action": "Apply protective fungicides such as Chlorothalonil, Mancozeb, or Azoxystrobin at first sign of concentric target-ring lesions.",
        "prevention": "Practice 3-year crop rotation, mulch soil to block spore splash, and ensure adequate nitrogen/potassium nutrition."
    },
    "potato_late_blight": {
        "crop": "Potato",
        "disease": "Late Blight",
        "severity": "Critical",
        "cause": "Oomycete Phytophthora infestans; spreads rapidly in cool, wet, humid weather and can destroy fields within days.",
        "action": "Immediately spray systemic + contact fungicides (e.g., Metalaxyl-M + Mancozeb or Cymoxanil). Destroy heavily blighted foliage to protect tubers.",
        "prevention": "Plant certified blight-free seed tubers, eliminate volunteer potato plants, and monitor local blight weather forecasts."
    },
    "potato_healthy": {
        "crop": "Potato",
        "disease": "Healthy Leaf",
        "severity": "None",
        "cause": "No disease detected.",
        "action": "Continue standard crop care and soil hilling.",
        "prevention": "Maintain morning irrigation so foliage dries quickly and inspect lower leaves weekly."
    },
    "tomato_bacterial_spot": {
        "crop": "Tomato",
        "disease": "Bacterial Spot",
        "severity": "High",
        "cause": "Xanthomonas bacteria causing dark water-soaked leaf spots and defoliation in warm, wet weather.",
        "action": "Apply fixed copper sprays + Mancozeb at early onset. Avoid working in fields while foliage is wet to prevent mechanical spread.",
        "prevention": "Sanitize pruning tools, use resistant varieties, and switch from overhead sprinklers to drip irrigation."
    },
    "tomato_early_blight": {
        "crop": "Tomato",
        "disease": "Early Blight",
        "severity": "Moderate-High",
        "cause": "Fungus Alternaria solani producing dark brown bullseye rings on older lower leaves.",
        "action": "Prune affected lower leaves and apply Chlorothalonil, Mancozeb, or Copper fungicide every 7–10 days.",
        "prevention": "Stake/cage tomatoes for airflow, apply organic mulch around stems, and rotate crops annually."
    },
    "tomato_late_blight": {
        "crop": "Tomato",
        "disease": "Late Blight",
        "severity": "Critical",
        "cause": "Phytophthora infestans causing irregular water-soaked gray-green lesions with white mold on undersides.",
        "action": "Apply targeted oomycete fungicides (e.g., Chlorothalonil, Copper, or Metalaxyl-based formulations) urgently. Bag and dispose of infected plants—do not compost.",
        "prevention": "Space plants generously, avoid evening watering, and choose Late Blight-resistant cultivars."
    },
    "tomato_leaf_mold": {
        "crop": "Tomato",
        "disease": "Leaf Mold",
        "severity": "Moderate",
        "cause": "Fungus Passalora fulva favored by high humidity (>85%) and poor greenhouse ventilation.",
        "action": "Increase airflow/ventilation immediately and apply Chlorothalonil or Copper-based fungicide to leaf undersides.",
        "prevention": "Keep greenhouse relative humidity below 85%, prune dense canopies, and water at soil level."
    },
    "tomato_septoria_leaf_spot": {
        "crop": "Tomato",
        "disease": "Septoria Leaf Spot",
        "severity": "Moderate-High",
        "cause": "Fungus Septoria lycopersici creating numerous small circular spots with gray centers and dark borders.",
        "action": "Remove infected lower foliage and apply Chlorothalonil, Mancozeb, or Copper fungicide on a 7-day schedule during wet weather.",
        "prevention": "Clear all crop debris after harvest, control solanaceous weeds, and mulch soil thoroughly."
    },
    "tomato_spider_mites_two_spotted_spider_mite": {
        "crop": "Tomato",
        "disease": "Two-Spotted Spider Mite Infestation",
        "severity": "Moderate",
        "cause": "Tetranychus urticae mites thriving in hot, dry, dusty conditions; causes yellow stippling and fine webbing.",
        "action": "Spray neem oil, insecticidal soap, or targeted miticides (e.g., Abamectin/Spiromesifen) thoroughly on leaf undersides.",
        "prevention": "Keep plants well-hydrated, mist dusty foliage periodically, and encourage predatory mites."
    },
    "tomato_target_spot": {
        "crop": "Tomato",
        "disease": "Target Spot",
        "severity": "Moderate",
        "cause": "Fungus Corynespora cassiicola causing brown zonate spots that can coalesce into blight.",
        "action": "Apply broad-spectrum protectant fungicides (Azoxystrobin, Chlorothalonil, or Mancozeb) and improve canopy ventilation.",
        "prevention": "Avoid excess nitrogen, remove infected debris, and rotate crops away from tomatoes."
    },
    "tomato_tomato_yellowleaf_curl_virus": {
        "crop": "Tomato",
        "disease": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "severity": "Critical",
        "cause": "Begomovirus transmitted by silverleaf whiteflies (Bemisia tabaci); no chemical cure once infected.",
        "action": "Uproot and destroy infected plants immediately to halt spread. Control whitefly vectors using yellow sticky traps, neem oil, or Imidacloprid.",
        "prevention": "Plant TYLCV-resistant varieties, use fine insect-proof netting in nurseries, and remove weed hosts."
    },
    "tomato_tomato_mosaic_virus": {
        "crop": "Tomato",
        "disease": "Tomato Mosaic Virus (ToMV)",
        "severity": "High",
        "cause": "Highly stable Tobamovirus spread mechanically by hands, tools, and tobacco products.",
        "action": "No chemical cure exists. Remove and destroy infected plants; disinfect hands with soap and tools with 10% bleach or milk solution.",
        "prevention": "Use certified virus-free seeds and resistant varieties; avoid handling tobacco near plants."
    },
    "tomato_healthy": {
        "crop": "Tomato",
        "disease": "Healthy Leaf",
        "severity": "None",
        "cause": "No disease detected.",
        "action": "No treatment required. Continue regular watering, staking, and balanced nutrient feeding.",
        "prevention": "Inspect leaf undersides weekly and remove lower leaves touching soil."
    }
}

def _normalize_key(raw_label: str) -> str:
    """Normalize varying Kaggle PlantVillage label strings into a canonical lookup key."""
    cleaned = raw_label.lower().replace("___", "_").replace("__", "_").replace("-", "_").replace(" ", "_")
    while "__" in cleaned:
        cleaned = cleaned.replace("__", "_")
    return cleaned.strip("_")

def get_disease_recommendation(raw_label: str) -> dict:
    """Return structured agronomist advice for any PlantVillage class label."""
    key = _normalize_key(raw_label)
    if key in DISEASE_KNOWLEDGE:
        return DISEASE_KNOWLEDGE[key]

    # Partial match fallback for 38-class or alternate naming formats
    for k, info in DISEASE_KNOWLEDGE.items():
        if k in key or key in k:
            return info

    # Generic safe fallback for any additional PlantVillage crop/disease
    readable = raw_label.replace("___", " - ").replace("__", " ").replace("_", " ").strip()
    is_healthy = "healthy" in key
    return {
        "crop": readable.split(" ")[0].title(),
        "disease": "Healthy Leaf" if is_healthy else readable,
        "severity": "None" if is_healthy else "Moderate-High",
        "cause": "No pathogen detected." if is_healthy else "Fungal, bacterial, or viral foliar infection detected by visual symptoms.",
        "action": (
            "No treatment required. Maintain routine irrigation and nutrition."
            if is_healthy else
            "Isolate affected foliage, avoid overhead irrigation, and consult a local agricultural extension officer for targeted fungicide/bactericide selection."
        ),
        "prevention": "Practice crop rotation, field sanitation, and regular weekly leaf monitoring."
    }
