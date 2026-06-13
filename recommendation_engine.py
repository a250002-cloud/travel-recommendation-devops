import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

class RecommendationEngine:
    def __init__(self, csv_path='dataset/indian_tourism.csv'):
        self.csv_path = csv_path
        self.df = None
        self.tfidf_matrix = None
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.load_data()

    def load_data(self):
        if os.path.exists(self.csv_path):
            self.df = pd.read_csv(self.csv_path)
            # Handle minor column name variations
            column_mapping = {
                'Place_Name': 'place_name',
                'State': 'state',
                'Category': 'category',
                'Description': 'description',
                'Rating': 'rating',
                'Estimated_Budget': 'budget',
                'Best_Season': 'season',
                'Duration_Days': 'duration',
                'Popularity': 'popularity',
                'Image_URL': 'image_url'
            }
            self.df.rename(columns=column_mapping, inplace=True)
            self._prepare_engine()
        else:
            print(f"Dataset not found at {self.csv_path}")

    def _prepare_engine(self):
        if self.df is not None:
            # Create combined features for TF-IDF
            # Category + State + Description + Best_Season
            self.df['combined_features'] = (
                self.df['category'].fillna('') + ' ' + 
                self.df['state'].fillna('') + ' ' + 
                self.df['description'].fillna('') + ' ' + 
                self.df['season'].fillna('')
            )
            self.tfidf_matrix = self.vectorizer.fit_transform(self.df['combined_features'])

    def get_recommendations(self, user_prefs, top_n=10):
        """
        user_prefs: dict containing budget, travelers, category, duration, season, state
        """
        if self.df is None:
            return []

        filtered_df = self.df.copy()
        
        # Step 1: Budget filtering (budget per person)
        if 'budget' in user_prefs and 'travelers' in user_prefs:
            budget_per_person = float(user_prefs['budget']) / int(user_prefs['travelers'])
            # Filter destinations where budget is within range (e.g., +/- 50% of user budget)
            filtered_df = filtered_df[filtered_df['budget'] <= budget_per_person * 1.5]

        # Step 2: Category filtering (if specified)
        if 'category' in user_prefs and user_prefs['category'] != 'Any':
            # We don't strictly filter out others, but we prioritize them in the ranking
            pass

        # Step 3: Duration filtering
        if 'duration' in user_prefs:
            duration = int(user_prefs['duration'])
            filtered_df = filtered_df[filtered_df['duration'] <= duration + 2]

        # Step 4: Season filtering
        if 'season' in user_prefs and user_prefs['season'] != 'Any':
            # Again, we can filter or just rank. Let's filter for strictness if requested.
            # filtered_df = filtered_df[filtered_df['season'].str.contains(user_prefs['season'], case=False)]
            pass

        if filtered_df.empty:
            filtered_df = self.df.head(20) # Fallback to some data if filtering is too strict

        # Step 5: ML Ranking using Cosine Similarity
        # Create a "pseudo-description" from user preferences
        user_profile = f"{user_prefs.get('category', '')} {user_prefs.get('state', '')} {user_prefs.get('season', '')}"
        user_vector = self.vectorizer.transform([user_profile])
        
        # Calculate similarity between user profile and ALL destinations in filtered_df
        indices = filtered_df.index.tolist()
        filtered_tfidf = self.tfidf_matrix[indices]
        
        similarities = cosine_similarity(user_vector, filtered_tfidf).flatten()
        
        # Add similarity score to filtered_df
        filtered_df = filtered_df.copy()
        filtered_df['similarity_score'] = similarities
        
        # Combine with popularity and rating for a final score
        filtered_df['final_score'] = (
            filtered_df['similarity_score'] * 0.6 + 
            (filtered_df['rating'] / 5.0) * 0.2 + 
            (filtered_df['popularity'] / 100.0) * 0.2
        )
        
        recommendations = filtered_df.sort_values(by='final_score', ascending=False).head(top_n)
        return recommendations.to_dict('records')

    def get_similar_destinations(self, destination_id, top_n=4):
        if self.df is None:
            return []
        
        # Find the index of the destination
        try:
            idx = self.df[self.df['id'] == destination_id].index[0]
        except (IndexError, KeyError):
            # If id column doesn't exist yet (before DB load), use place_name or index
            if 'place_name' in self.df.columns:
                try:
                    # For demo, if destination_id is a name
                    idx = self.df[self.df['place_name'] == destination_id].index[0]
                except:
                    return []
            else:
                return []

        sim_scores = list(enumerate(cosine_similarity(self.tfidf_matrix[idx], self.tfidf_matrix).flatten()))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get top similar destinations (excluding itself)
        sim_indices = [i[0] for i in sim_scores[1:top_n+1]]
        return self.df.iloc[sim_indices].to_dict('records')

if __name__ == "__main__":
    # Test the engine
    engine = RecommendationEngine('travel_recommendation_system/dataset/indian_tourism.csv')
    prefs = {
        'budget': 20000,
        'travelers': 2,
        'category': 'Beach',
        'duration': 5,
        'season': 'Winter',
        'state': 'Goa'
    }
    recs = engine.get_recommendations(prefs)
    print(f"Top Recommendation: {recs[0]['place_name']} with score {recs[0]['final_score']}")
    
    similar = engine.get_similar_destinations(recs[0]['place_name'])
    print(f"Similar to {recs[0]['place_name']}: {[d['place_name'] for d in similar]}")
