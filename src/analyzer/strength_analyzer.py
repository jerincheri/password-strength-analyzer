class StrengthAnalyzer:
    def __init__(self):
        pass

    def analyze_password(self, password):
        from zxcvbn import zxcvbn
        
        result = zxcvbn(password)
        score = result['score']
        feedback = result['feedback']['suggestions']
        
        return {
            'score': score,
            'feedback': feedback
        }