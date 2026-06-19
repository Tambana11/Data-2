pasta = ("pasta arabia", "Italia", 20, "medium")
biryani = ("chicken biryani", "India", 45, "hard")

print("Recipe 1: ", pasta)
print("name: ", pasta[0])
print("cuisine: ", pasta[1])
print("difficulty:", pasta[-1])

all_recipes = (pasta, biryani)
print("\nFirst recipe name: ", all_recipes[0][0])
print("Second recipe time: ", all_recipes[1][2], "minutes")
print("Pasta details (sliced):", pasta[1:3])

print("\nPasta recipe details: ")
for detail in pasta:
    print(" -", detail)

pasta_ingredients = {"tomatoes", "garlic", "olive oil", "chilli", "pasta", "garlic"}
biryani_ingredients = {"chicken", "rice", "spices", "tomatoes", "onions", "garlic"}
print("\nPasta ingredients: ", pasta_ingredients)
print("Biryani ingredients: ", biryani_ingredients)
print("Total pasta ingredients:", len(pasta_ingredients))

pasta_ingredients.add("parmesian")
pasta_ingredients.discard("chilli")
print("\nUpdated pasta ingredients: ", pasta_ingredients)

all_ingredients = pasta_ingredients.union(biryani_ingredients)
common_ingredients = pasta_ingredients.intersection(biryani_ingredients)
only_pasta_ingredients = pasta_ingredients.difference(biryani_ingredients)
unique_ingredients = pasta_ingredients.symmetric_difference(biryani_ingredients)

print("\nAll ingredients(union): ", all_ingredients)
print("Common ingredients(intersection): ", common_ingredients)
print("Only pasta ingredients(difference): ", only_pasta_ingredients)
print("Unique ingredients(symmetric difference): ", unique_ingredients)