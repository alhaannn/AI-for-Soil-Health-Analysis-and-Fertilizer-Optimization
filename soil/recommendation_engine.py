"""
AI-based Fertilizer Recommendation Engine

Simple rule-based AI engine that analyzes soil test data and crop requirements
to generate optimal fertilizer recommendations with cost and efficiency analysis.
"""

from decimal import Decimal


class FertilizerRecommendationEngine:
    """AI engine for generating fertilizer recommendations"""
    
    # Average fertilizer costs per kg (in rupees/USD - adjust as needed)
    FERTILIZER_COSTS = {
        'urea': 6.0,           # Nitrogen source
        'dap': 25.0,           # Di-ammonium phosphate (N+P)
        'mop': 18.0,           # Muriate of Potash (Potassium)
        'npk_complex': 22.0,   # NPK complex fertilizer
        'organic': 8.0,        # Organic compost/manure
    }
    
    # Nutrient content in fertilizers (percentage)
    NUTRIENT_CONTENT = {
        'urea': {'N': 46, 'P': 0, 'K': 0},
        'dap': {'N': 18, 'P': 46, 'K': 0},
        'mop': {'N': 0, 'P': 0, 'K': 60},
        'npk_complex': {'N': 19, 'P': 19, 'K': 19},
        'organic': {'N': 1, 'P': 1, 'K': 1},
    }
    
    def __init__(self, soil_test, crop):
        """
        Initialize the recommendation engine
        
        Args:
            soil_test: SoilTest instance
            crop: Crop instance
        """
        self.soil_test = soil_test
        self.crop = crop
        
        # Calculate nutrient gaps
        self.nitrogen_gap = crop.nitrogen_req - soil_test.nitrogen
        self.phosphorus_gap = crop.phosphorus_req - soil_test.phosphorus
        self.potassium_gap = crop.potassium_req - soil_test.potassium
    
    def generate_recommendation(self):
        """
        Generate complete fertilizer recommendation
        
        Returns:
            dict: Complete recommendation data
        """
        # Calculate fertilizer requirements
        fertilizer_plan = self._calculate_fertilizer_requirements()
        
        # Calculate costs
        cost_estimate = self._calculate_cost(fertilizer_plan)
        
        # Calculate efficiency score
        efficiency_score = self._calculate_efficiency_score()
        
        # Generate detailed recommendations text
        recommendations_text = self._generate_recommendations_text(fertilizer_plan)
        
        return {
            'recommendations': recommendations_text,
            'nitrogen_gap': round(self.nitrogen_gap, 2),
            'phosphorus_gap': round(self.phosphorus_gap, 2),
            'potassium_gap': round(self.potassium_gap, 2),
            'cost_estimate': Decimal(str(round(cost_estimate, 2))),
            'efficiency_score': round(efficiency_score, 2),
            'fertilizer_plan': fertilizer_plan
        }
    
    def _calculate_fertilizer_requirements(self):
        """
        Calculate specific fertilizer types and quantities needed
        
        Returns:
            dict: Fertilizer types and quantities (kg/ha)
        """
        plan = {}
        
        # If all nutrients are sufficient or excess, no fertilizer needed
        if self.nitrogen_gap <= 0 and self.phosphorus_gap <= 0 and self.potassium_gap <= 0:
            return {'message': 'No additional fertilizers needed - soil has sufficient nutrients'}
        
        # Strategy: Use specific fertilizers for deficient nutrients
        
        # Nitrogen deficiency
        if self.nitrogen_gap > 0:
            # Use Urea for nitrogen
            urea_needed = (self.nitrogen_gap / self.NUTRIENT_CONTENT['urea']['N']) * 100
            plan['urea'] = round(urea_needed, 2)
        
        # Phosphorus deficiency
        if self.phosphorus_gap > 0:
            # Use DAP for phosphorus
            dap_needed = (self.phosphorus_gap / self.NUTRIENT_CONTENT['dap']['P']) * 100
            plan['dap'] = round(dap_needed, 2)
        
        # Potassium deficiency
        if self.potassium_gap > 0:
            # Use MOP for potassium
            mop_needed = (self.potassium_gap / self.NUTRIENT_CONTENT['mop']['K']) * 100
            plan['mop'] = round(mop_needed, 2)
        
        # Add organic matter recommendation if low
        if self.soil_test.organic_matter < 3.0:
            plan['organic'] = 500.0  # Add 500 kg/ha of organic matter
        
        return plan
    
    def _calculate_cost(self, fertilizer_plan):
        """
        Calculate total fertilizer cost
        
        Args:
            fertilizer_plan: Dictionary of fertilizer types and quantities
            
        Returns:
            float: Total cost estimate
        """
        if isinstance(fertilizer_plan, dict) and 'message' in fertilizer_plan:
            return 0.0
        
        total_cost = 0.0
        for fertilizer, quantity in fertilizer_plan.items():
            cost_per_kg = self.FERTILIZER_COSTS.get(fertilizer, 0)
            total_cost += quantity * cost_per_kg
        
        return total_cost
    
    def _calculate_efficiency_score(self):
        """
        Calculate nutrient efficiency score (0-100)
        
        Higher score = better nutrient balance and soil health
        
        Returns:
            float: Efficiency score
        """
        score = 0
        
        # 1. Nutrient balance score (40 points)
        # Penalize large deficits or surpluses
        balance_score = 0
        
        # Nitrogen balance
        if abs(self.nitrogen_gap) <= 10:
            balance_score += 13.33
        elif abs(self.nitrogen_gap) <= 30:
            balance_score += 10
        elif abs(self.nitrogen_gap) <= 50:
            balance_score += 5
        
        # Phosphorus balance
        if abs(self.phosphorus_gap) <= 5:
            balance_score += 13.33
        elif abs(self.phosphorus_gap) <= 15:
            balance_score += 10
        elif abs(self.phosphorus_gap) <= 25:
            balance_score += 5
        
        # Potassium balance
        if abs(self.potassium_gap) <= 20:
            balance_score += 13.34
        elif abs(self.potassium_gap) <= 50:
            balance_score += 10
        elif abs(self.potassium_gap) <= 80:
            balance_score += 5
        
        score += balance_score
        
        # 2. pH compatibility (30 points)
        if self.crop.ph_min <= self.soil_test.ph <= self.crop.ph_max:
            score += 30
        elif abs(self.soil_test.ph - self.crop.ph_min) <= 0.5 or abs(self.soil_test.ph - self.crop.ph_max) <= 0.5:
            score += 20
        else:
            score += 10
        
        # 3. Organic matter level (20 points)
        if self.soil_test.organic_matter >= 3.0:
            score += 20
        elif self.soil_test.organic_matter >= 2.0:
            score += 15
        elif self.soil_test.organic_matter >= 1.0:
            score += 10
        else:
            score += 5
        
        # 4. Moisture adequacy (10 points)
        if 25 <= self.soil_test.moisture <= 55:
            score += 10
        elif 20 <= self.soil_test.moisture <= 65:
            score += 7
        else:
            score += 4
        
        return min(score, 100)  # Cap at 100
    
    def _generate_recommendations_text(self, fertilizer_plan):
        """
        Generate human-readable recommendations
        
        Args:
            fertilizer_plan: Dictionary of fertilizer types and quantities
            
        Returns:
            str: Detailed recommendations text
        """
        lines = []
        lines.append(f"=== FERTILIZER RECOMMENDATION FOR {self.crop.name.upper()} ===\n")
        lines.append(f"Location: {self.soil_test.location}")
        lines.append(f"Test Date: {self.soil_test.date}\n")
        
        # Soil health summary
        from .utils import calculate_health_score, classify_soil
        health_score = calculate_health_score(self.soil_test)
        classification = classify_soil(health_score)
        lines.append(f"Soil Health: {health_score}/100 ({classification})\n")
        
        # Nutrient gaps analysis
        lines.append("--- NUTRIENT ANALYSIS ---")
        lines.append(f"Nitrogen (N):   Current: {self.soil_test.nitrogen:.1f} kg/ha | Required: {self.crop.nitrogen_req:.1f} kg/ha | Gap: {self.nitrogen_gap:+.1f} kg/ha")
        lines.append(f"Phosphorus (P): Current: {self.soil_test.phosphorus:.1f} kg/ha | Required: {self.crop.phosphorus_req:.1f} kg/ha | Gap: {self.phosphorus_gap:+.1f} kg/ha")
        lines.append(f"Potassium (K):  Current: {self.soil_test.potassium:.1f} kg/ha | Required: {self.crop.potassium_req:.1f} kg/ha | Gap: {self.potassium_gap:+.1f} kg/ha\n")
        
        # Fertilizer recommendations
        lines.append("--- FERTILIZER RECOMMENDATIONS ---")
        
        if isinstance(fertilizer_plan, dict) and 'message' in fertilizer_plan:
            lines.append(f"✓ {fertilizer_plan['message']}")
        else:
            for fertilizer, quantity in fertilizer_plan.items():
                fertilizer_names = {
                    'urea': 'Urea (46% N)',
                    'dap': 'DAP (18% N, 46% P)',
                    'mop': 'MOP (60% K)',
                    'npk_complex': 'NPK Complex (19-19-19)',
                    'organic': 'Organic Compost/Manure'
                }
                name = fertilizer_names.get(fertilizer, fertilizer)
                lines.append(f"• {name}: {quantity:.1f} kg/ha")
        
        # pH adjustment if needed
        if self.soil_test.ph < self.crop.ph_min:
            deficit = self.crop.ph_min - self.soil_test.ph
            lines.append(f"\n⚠️ pH Adjustment: Apply lime to increase pH by {deficit:.1f} units")
        elif self.soil_test.ph > self.crop.ph_max:
            excess = self.soil_test.ph - self.crop.ph_max
            lines.append(f"\n⚠️ pH Adjustment: Apply sulfur to decrease pH by {excess:.1f} units")
        
        # Additional recommendations
        lines.append("\n--- ADDITIONAL RECOMMENDATIONS ---")
        
        if self.soil_test.organic_matter < 3.0:
            lines.append("• Increase organic matter through compost or green manure")
        
        if self.soil_test.moisture < 25:
            lines.append("• Ensure adequate irrigation before and after planting")
        elif self.soil_test.moisture > 65:
            lines.append("• Improve drainage to prevent waterlogging")
        
        # Application timing
        lines.append("\n--- APPLICATION TIMING ---")
        lines.append(f"• Best planting season for {self.crop.name}: {self.crop.growing_season}")
        lines.append("• Apply basal dose (50% N, 100% P, 50% K) at planting")
        lines.append("• Apply remaining nitrogen in 2-3 split doses during crop growth")
        
        return "\n".join(lines)


def generate_recommendation(soil_test, crop):
    """
    Convenience function to generate recommendation
    
    Args:
        soil_test: SoilTest instance
        crop: Crop instance
        
    Returns:
        dict: Recommendation data ready for FertilizerRecommendation model
    """
    engine = FertilizerRecommendationEngine(soil_test, crop)
    return engine.generate_recommendation()
