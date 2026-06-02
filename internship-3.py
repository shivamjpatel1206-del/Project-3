def get_recommendations(user_prefs, item_database):
    recommendations = []
    
    # Convert user preferences to a set for easy math operations
    user_set = set(user_prefs)
    
    for item_name, item_tags in item_database.items():
        item_set = set(item_tags)
        
        # Find how many tags match between the user and the item
        matching_tags = user_set.intersection(item_set)
        score = len(matching_tags)
        
        # If there's at least one match, consider it a recommendation
        if score > 0:
            # We can also calculate Jaccard Similarity for a normalized percentage
            total_unique_tags = len(user_set.union(item_set))
            similarity_percentage = (score / total_unique_tags) * 100
            
            recommendations.append({
                "item": item_name,
                "matches": list(matching_tags),
                "score": round(similarity_percentage, 1)
            })
            
    # Sort the list so the highest score is at the top
    recommendations.sort(key=lambda x: x['score'], reverse=True)
    return recommendations

# --- Example Usage ---
# 1. The Database
movies = {
    "The Matrix": ["Action", "Sci-Fi", "Dark"],
    "Inception": ["Action", "Sci-Fi", "Thoughtful"],
    "Toy Story": ["Comedy", "Family", "Light"],
    "The Dark Knight": ["Action", "Crime", "Dark"],
    "Interstellar": ["Sci-Fi", "Drama", "Thoughtful"]
}

# 2. User Input
current_user_preferences = ["Sci-Fi", "Thoughtful", "Drama"]

# 3. Execution
results = get_recommendations(current_user_preferences, movies)

print("Recommended for you:")
for rec in results:
    print(f"- {rec['item']} ({rec['score']}% match) | Matched on: {rec['matches']}")