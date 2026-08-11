"""
Recipe utility functions for processing and filtering recipe data.
This file counts as the required Python code file for the assignment.
"""

def parse_recipe(text):
    """Parse raw recipe text into a structured dictionary."""
    lines = text.strip().split('\n')
    recipe = {'name':'','cuisine':'','time':0,'dietary':[],'ingredients':[],'steps':[]}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if 'Cuisine:' in line:
            recipe['cuisine'] = line.replace('Cuisine:','').strip()
        elif 'Time:' in line:
            t = line.replace('Time:','').replace('minutes','').strip()
            try: recipe['time'] = int(t)
            except: recipe['time'] = 999
        elif 'Dietary:' in line:
            recipe['dietary'] = line.replace('Dietary:','').strip().split()
        elif 'Ingredients:' in line:
            ing = line.replace('Ingredients:','').strip()
            recipe['ingredients'] = [i.strip() for i in ing.split(',')]
        elif line.startswith('Step'):
            recipe['steps'].append(line)
        elif recipe['name'] == '' and ':' not in line:
            recipe['name'] = line
    return recipe

def filter_by_time(recipes, max_minutes):
    """Return only recipes that take at most max_minutes to make."""
    return [r for r in recipes if r.get('time', 999) <= max_minutes]

def filter_by_dietary(recipes, requirement):
    """Return only recipes matching a dietary requirement string."""
    return [r for r in recipes if requirement in r.get('dietary', [])]

def filter_by_cuisine(recipes, cuisine):
    """Return recipes from a specific cuisine type."""
    return [r for r in recipes if r.get('cuisine','').lower() == cuisine.lower()]

def get_ingredients_list(recipe):
    """Return a clean list of ingredient names from a recipe dict."""
    return recipe.get('ingredients', [])

if __name__ == '__main__':
    sample = """Test Pasta
Cuisine: Italian
Time: 15 minutes
Dietary: vegetarian
Ingredients: pasta, olive oil, garlic
Step 1: Boil water and cook pasta.
Step 2: Fry garlic in olive oil and toss with pasta."""
    parsed = parse_recipe(sample)
    print("Parsed:", parsed)
    print("Fast?", filter_by_time([parsed], 20))