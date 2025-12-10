"""
User Profile Configuration

This profile is used by the CuratorAgent to personalize article ranking and curation.
Customize this profile to match your interests, background, and preferences.

The system uses this profile to:
- Rank articles by relevance to your interests
- Filter content based on your expertise level
- Prioritize content types you prefer
- Generate personalized email digests
"""
USER_PROFILE = {
    "name": "Your Name",  # Used in email greetings
    "title": "Software Engineer",  # Your professional title
    "background": "Software engineer with interest in AI/ML technologies, practical applications, and staying current with industry developments",
    "interests": [
        # Add your specific interests here - these are used to rank article relevance
        # Example interests:
        "Large Language Models (LLMs) and their applications",
        "Retrieval-Augmented Generation (RAG) systems",
        "AI agent architectures and frameworks",
        "Multimodal AI and vision-language models",
        "AI safety and alignment research",
        "Production AI systems and MLOps",
        "Real-world AI applications and case studies",
        "Technical tutorials and implementation guides",
        "Research papers with practical implications",
        "AI infrastructure and scaling challenges"
    ],
    "preferences": {
        # Content preference flags - set to True/False based on your preferences
        "prefer_practical": True,  # Prefer practical, actionable content
        "prefer_technical_depth": True,  # Prefer deep technical content
        "prefer_research_breakthroughs": True,  # Prefer cutting-edge research
        "prefer_production_focus": True,  # Prefer production/engineering focus
        "avoid_marketing_hype": True  # Filter out marketing-heavy content
    },
    "expertise_level": "Advanced"  # Options: "Beginner", "Intermediate", "Advanced", "Expert"
}

