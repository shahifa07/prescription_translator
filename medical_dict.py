# medical_dict.py

# Dictionary of common medical abbreviations (expand this significantly for production use)
MEDICAL_DICT = {
    "bid": "Twice a day",
    "tid": "Three times a day",
    "qid": "Four times a day",
    "qd": "Once a day",
    "po": "By mouth (oral)",
    "prn": "As needed",
    "tab": "Tablet",
    "cap": "Capsule",
    "stat": "Immediately",
    "mg": "Milligrams",
    "ml": "Milliliters",
    "utd": "As directed",
    # Add common drug names and dosages if necessary, e.g.,
    # "metformin 500": "Metformin 500 mg",
}

def translate_medical_text(text):
    """
    Translates raw OCR text using the medical dictionary.
    """
    # Normalize text (lower case and split into words)
    words = text.lower().split()
    translated_words = []

    for word in words:
        # Clean up punctuation attached to words
        clean_word = word.strip(".,()[]{}").lower()
        
        # Check if the cleaned word is in the dictionary
        if clean_word in MEDICAL_DICT:
            # Append the full translation and original punctuation
            translated_words.append(MEDICAL_DICT[clean_word])
        else:
            # Keep the original word if no match is found
            translated_words.append(word)

    # Reconstruct the sentence/text
    return " ".join(translated_words)

# Example Usage (for testing the module directly):
# raw = "Tab Metformin 500mg BID with food."
# print(translate_medical_text(raw)) # Output: Tablet Metformin 500mg Twice a day with food.