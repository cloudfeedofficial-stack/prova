import random

def get_predictions(league, date=None, bet_type=None):
    """
    This is a mock scraper that returns sample prediction data.
    In a real application, you would use an API key to fetch real data.
    """
    # Sample data for different leagues
    sample_data = {
        "Ligue 1": [
            {"team1": "PSG", "team2": "Lyon", "odd1": "1.50", "oddN": "4.00", "odd2": "6.00"},
            {"team1": "Marseille", "team2": "Monaco", "odd1": "2.20", "oddN": "3.50", "odd2": "3.00"},
        ],
        "Premier League": [
            {"team1": "Man City", "team2": "Liverpool", "odd1": "1.80", "oddN": "3.80", "odd2": "4.00"},
            {"team1": "Arsenal", "team2": "Chelsea", "odd1": "2.10", "oddN": "3.40", "odd2": "3.20"},
        ],
        "Serie A": [
            {"team1": "Juventus", "team2": "Inter", "odd1": "2.50", "oddN": "3.20", "odd2": "2.80"},
            {"team1": "Milan", "team2": "Napoli", "odd1": "2.30", "oddN": "3.30", "odd2": "2.90"},
        ]
    }

    # Simulate filtering by league
    if league in sample_data:
        predictions = sample_data[league]

        # Simulate filtering by bet_type (this is just a placeholder)
        if bet_type == 'goal_nogoal':
            for p in predictions:
                p['odd1_label'] = 'Goal'
                p['odd2_label'] = 'No Goal'
                p['odd1'] = str(round(random.uniform(1.5, 2.5), 2))
                p['odd2'] = str(round(random.uniform(1.5, 2.5), 2))
                p.pop('oddN', None)
        elif bet_type == 'over_under':
             for p in predictions:
                p['odd1_label'] = 'Over 2.5'
                p['odd2_label'] = 'Under 2.5'
                p['odd1'] = str(round(random.uniform(1.7, 2.2), 2))
                p['odd2'] = str(round(random.uniform(1.7, 2.2), 2))
                p.pop('oddN', None)

        return predictions
    else:
        return []

if __name__ == '__main__':
    # Example of how to use the function
    ligue1_predictions = get_predictions('Ligue 1', bet_type='classic')
    print("Ligue 1 Predictions (Classic):")
    if ligue1_predictions:
        for p in ligue1_predictions:
            print(p)

    premier_league_predictions = get_predictions('Premier League', bet_type='goal_nogoal')
    print("\nPremier League Predictions (Goal/No Goal):")
    if premier_league_predictions:
        for p in premier_league_predictions:
            print(p)

    serie_a_predictions = get_predictions('Serie A', bet_type='over_under')
    print("\nSerie A Predictions (Over/Under):")
    if serie_a_predictions:
        for p in serie_a_predictions:
            print(p)
