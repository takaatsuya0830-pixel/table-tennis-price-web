import re
import json

class Normalizer:
    def __init__(self):
        # Manual mapping for hard cases
        self.manual_map = {
            "T-05": "Tenergy 05",
            "D-05": "Dignics 05",
        }
        try:
            from janome.tokenizer import Tokenizer
            self.tokenizer = Tokenizer()
            self.has_janome = True
        except ImportError:
            self.has_janome = False
            print("Janome not found. Falling back to simple whitespace splitting.")

    def normalize(self, raw_title, product_list):
        """
        Attempts to find a matching Product for the given raw_title.
        Returns a Product instance or None.
        """
        # Step 0: Preprocessing (full-width to half-width, lowercase)
        clean_title = self._clean_text(raw_title)

        # Step 1: Manual Map check
        for key, val in self.manual_map.items():
            if key.lower() in clean_title:
                # Find product by name from manual map
                for p in product_list:
                    if p.product_name.lower() == val.lower():
                        return p

        # Step 2: Exact keyword match from Product.search_keywords
        best_match = None
        max_score = 0

        for product in product_list:
            keywords = json.loads(product.search_keywords)
            score = 0
            for kw in keywords:
                # Apply the same cleaning rules to the keyword
                clean_kw = self._clean_text(kw)
                
                if clean_kw and clean_kw in clean_title:
                    score += len(kw) # Longer matches are better
            
            if score > max_score:
                max_score = score
                best_match = product
        
        if best_match:
            return best_match

        # Step 3: Token-based matching (if Janome is available)
        if self.has_janome:
            try:
                tokens = [token.surface for token in self.tokenizer.tokenize(clean_title)]
            except Exception:
                pass
            # Logic: filtering out noise tokens (colors, 'Rubber', etc) implementation omitted for brevity in prototype
            # Validation: if significant tokens match a product name
            pass 
        
        return None

    def _clean_text(self, text):
        # Simple normalization
        text = text.lower()
        # Replace full-width alphanumerics (basic implementation)
        text = text.translate(str.maketrans({chr(0xFF01 + i): chr(0x21 + i) for i in range(94)}))
        
        # Remove noise characters that interfere with matching
        text = text.replace('・', '').replace(' ', '').replace('　', '').replace('-', '')
        
        return text
