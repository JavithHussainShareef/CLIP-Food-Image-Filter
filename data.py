# import os
# import shutil
# from PIL import Image
# from transformers import CLIPProcessor, CLIPModel
# import torch

# # Load CLIP model
# model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
# processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
# model.eval()

# # Define source and destination paths
# source_root = 'W1'
# dest_root = 'Cleaned_Dataset'



# food_prompts = [
#     "a plate of food", "a photo of pasta", "a bowl of rice", "a slice of pizza",
#     "a salad bowl", "a hamburger", "a dessert on a plate", "a meal", "sushi", "a cake"
# ]

# # Loop through main folders: 0 and 1
# for main_folder in ['0', '1']:
#     main_path = os.path.join(source_root, main_folder)
#     for subfolder in os.listdir(main_path):
#         sub_path = os.path.join(main_path, subfolder)
#         if not os.path.isdir(sub_path):
#             continue

#         dest_sub_path = os.path.join(dest_root, main_folder, subfolder)
#         os.makedirs(dest_sub_path, exist_ok=True)

#         for img_file in os.listdir(sub_path):
#             try:
#                 img_path = os.path.join(sub_path, img_file)
#                 img = Image.open(img_path).convert("RGB")

#                 inputs = processor(text=food_prompts, images=img, return_tensors="pt", padding=True)
#                 outputs = model(**inputs)

#                 probs = outputs.logits_per_image.softmax(dim=1)[0]
#                 max_prob = probs.max().item()

#                 if max_prob >= 0.70:
#                     shutil.copy(img_path, os.path.join(dest_sub_path, img_file))
#                     print(f"[KEPT] {img_path}")
#                 else:
#                     print(f"[REMOVED] {img_path}")
#             except Exception as e:
#                 print(f"[ERROR] {img_path}: {e}")

# source_root = 'W1'
# dest_root = 'Cleaned_Dataset'

import os
import shutil
from PIL import Image
from transformers import CLIPProcessor, CLIPModel
import torch

# Load model & processor
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
model.eval()

# Source and destination paths
source_root = 'W1'
dest_root = 'Cleaned_Dataset2'


food_prompts = [

    # 🍽️ General / Abstract
    "a plate of food", "a cooked meal", "a bowl of food", "a close-up of a dish",
    "a traditional food", "a home-cooked meal", "a full-course dinner", "a food platter",

    # 🥬 Raw Food / Produce
    "a cabbage", "lettuce", "broccoli", "tomato", "potato", "onion", "garlic",
    "apple", "banana", "grapes", "mango", "watermelon", "papaya", "carrot", "cucumber",
    "chili pepper", "eggplant", "okra", "radish", "beetroot", "zucchini", "spinach",

    # 🥖 Breads
    "a loaf of bread", "baguette", "naan", "roti", "paratha", "tortilla", "pita bread",
    "garlic bread", "flatbread", "multigrain bread", "toast", "stuffed naan", "kulcha",

    # 🍳 Breakfast
    "pancakes", "waffles", "cereal", "omelette", "boiled eggs", "toast with butter",
    "bagel with cream cheese", "smoothie bowl", "hash browns", "breakfast sandwich",
    "breakfast platter", "french toast", "scrambled eggs",

    # 🍔 Fast Food / Western
    "hamburger", "cheeseburger", "hot dog", "fried chicken", "chicken nuggets", "fries",
    "pizza", "pepperoni pizza", "club sandwich", "grilled cheese", "bacon sandwich",
    "fish and chips", "corn dog", "chicken burger", "onion rings",

    # 🍜 Asian / Eastern
    "sushi", "sashimi", "ramen", "pho", "pad thai", "bibimbap", "kimchi", "udon",
    "miso soup", "spring rolls", "dumplings", "teriyaki chicken", "fried rice",
    "chow mein", "laksa", "banh mi", "hot pot", "tofu stir fry",

    # 🍛 Indian / South Asian
    "biryani", "butter chicken", "paneer tikka", "tandoori chicken", "dal", "sambar",
    "idli", "dosa", "vada", "chole bhature", "pav bhaji", "keema", "korma", "paratha",
    "kebabs", "raita", "litti chokha", "vegetable curry", "basmati rice", "chicken curry",

    # 🌮 Latin American / Middle Eastern / African
    "tacos", "burrito", "quesadilla", "nachos", "guacamole", "empanadas", "tamales",
    "pupusas", "ceviche", "arepas", "shawarma", "hummus", "falafel", "kebab",
    "tagine", "jollof rice", "fufu", "egusi soup", "injera", "berbere chicken",

    # 🧁 Desserts
    "cake", "cupcake", "brownies", "cookies", "ice cream", "cheesecake", "pudding",
    "mousse", "pie", "tiramisu", "macarons", "baklava", "donuts", "banana bread",
    "gulab jamun", "jalebi", "halwa", "barfi", "ladoos", "knafeh", "churros", "trifle",

    # 🥗 Healthy / Modern Bowls
    "salad", "fruit bowl", "quinoa bowl", "poke bowl", "protein bowl", "chickpea salad",
    "avocado toast", "plant-based dish", "vegan meal", "gluten-free meal", "smoothie bowl",
    "grilled vegetables", "roasted sweet potatoes", "hummus with vegetables",

    # 🥤 Beverages
    "a glass of juice", "a smoothie", "a milkshake", "a cup of coffee", "a cup of tea",
    "a glass of wine", "a bottle of beer", "a cocktail", "bubble tea", "iced tea",
    "hot chocolate", "matcha latte", "espresso", "a soda can", "energy drink",

    # 🍲 Miscellaneous / Sauces / Preserved
    "a jar of salted caramel sauce", "a jar of jam", "a jar of pickles", "salad dressing",
    "hot sauce", "soy sauce", "a glass jar of honey", "a bowl of chutney", "a bottle of ketchup",
    "a food spread", "a condiment", "a dessert topping", "a spoon dipped in sauce"
]



# Walk through all subdirectories and files
for root, dirs, files in os.walk(source_root):
    for file in files:
        if not file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.gif')):
            continue

        img_path = os.path.join(root, file)

        try:
            # Open and evaluate image
            img = Image.open(img_path).convert("RGB")
            inputs = processor(text=food_prompts, images=img, return_tensors="pt", padding=True)
            outputs = model(**inputs)
            probs = outputs.logits_per_image.softmax(dim=1)[0]
            max_prob = probs.max().item()

            print(f"{img_path} → Max Prob: {max_prob:.2f}")

            if max_prob >= 0.60:
                # Create mirrored path in cleaned dataset
                relative_path = os.path.relpath(root, source_root)
                dest_dir = os.path.join(dest_root, relative_path)
                os.makedirs(dest_dir, exist_ok=True)

                # Copy image
                shutil.copy(img_path, os.path.join(dest_dir, file))
                print(f"[KEPT]    {img_path}")
            else:
                print(f"[SKIPPED] {img_path}")

        except Exception as e:
            print(f"[ERROR]   {img_path}: {e}")


