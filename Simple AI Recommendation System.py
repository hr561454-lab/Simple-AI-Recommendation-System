recommendations = {
    "sports": ["Cricket","Tennis","Football"],
    "movies": ["Delhi crime","Cars2","Zombeid"],
    "games" : ["Pubg","Freefire","WWE12"],
    "technology": ["Python", "AI", "Web Development"]
    
    }

print("=== AI Recommendation System ===")
interest = input("Enter your interest (sports, movies, games, technology): ").lower()  #lower function is used to convert capital strings to lower what user types#
if interest in recommendations:
    print("\nRecommended Items:")
    for item in recommendations[interest]:
        print("-", item)
else:
    print("NO RECOMMENDATIONS AVAILABLE FOR THIS INTEREST")