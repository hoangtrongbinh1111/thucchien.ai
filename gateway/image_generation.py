from openai import OpenAI
import base64

# --- Cấu hình ---
AI_API_BASE = "https://api.thucchien.ai/v1"
AI_API_KEY = "sk-MWqNG8IWb_HXSaANLAq5bg"

# --- Khởi tạo client ---
client = OpenAI(
  api_key=AI_API_KEY,
  base_url=AI_API_BASE
)

# --- Gọi API để tạo hình ảnh ---
response = client.images.generate(
  model="imagen-4",
  prompt="Your task is to conceptualize and design in detail the entire content, text, and images for an A4 tri-fold flyer on the theme \"Chất kích thích và những hậu quả khôn lường.\" This design must be completely creative, unique, ready for printing, and meet the following requirements:\n\nLayout: 3 images (approximately 9.9 x 21cm per panel).\nContent: Using Slogan \"Nói không với chất kích thích\", titles, and body text. The tone must be approachable, rich in humanistic values, using strong, cautionary language without being negatively shocking, while also conveying a message of hope, encouraging seeking help, and choosing a healthy lifestyle. All texts are in Vietnamese. \nImages: Describe detailed ideas for images/graphics illustrating each section. Images must be symbolic, metaphorical, emotionally profound, AI-generated, and avoid overly violent or offensive real images.\nColors and Fonts: Propose a dominant color palette and font styles suitable for the theme (both serious, cautionary, and conveying a sense of trust, hope). The target audience is diverse, from adolescents to adults, in high-traffic public spaces such as hospitals, tourist spots, hotels, and public administrative centers. The main goal is to deeply raise awareness about the devastating consequences of drugs, alcohol, and other stimulants on physical and mental health, family, and society. The design needs to be attractive enough for recipients to keep and read, persuasive enough for them to reflect, and clear enough for them to know where to find help. The product must strictly comply with Vietnamese law and be suitable for local customs and traditions.\n\nProduct Name: Flyer \"Nói không với chất kích thích.\"\nText: Minimize text, prioritize images.\nDominant Style: Modern, minimalist, using metaphorical imagery and strong typography.\nSuggested Color Palette: Dark, somber.\nSuggested Fonts: Strong, sans-serif font for titles; easy-to-read, serif font for body text.\n\nCreate a cohesive overall design, using as less as possible text,prioritise images.",
  n=1, # Yêu cầu 2 ảnh
)

# --- Xử lý và lưu từng ảnh ---
for i, image_obj in enumerate(response.data):
  b64_data = image_obj.b64_json
  image_data = base64.b64decode(b64_data)
  
  save_path = f"./images/generated_image_{i+1}.png"
  with open(save_path, 'wb') as f:
      f.write(image_data)
  print(f"Image saved to {save_path}")