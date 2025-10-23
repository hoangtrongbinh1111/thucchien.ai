from openai import OpenAI

# --- Cấu hình ---
# Thay <your_api_key> bằng API key của bạn
client = OpenAI(
  api_key="sk-MWqNG8IWb_HXSaANLAq5bg",
  base_url="https://api.thucchien.ai"
)

# --- Thực thi ---
response = client.chat.completions.create(
  model="gemini-2.5-pro", # Chọn model bạn muốn
  messages=[
    {
      "role": "system",
      "content": "Bạn là nhà tuyên truyền"
    },
      {
          "role": "user",
          "content": "Hãy viết lại mô tả sau: Gồm 6 panel, sử dụng hình ảnh màu u tối, tạo cảm giác nguy hiểm, sợ hãi. Hướng tới đối tượng là moi người, nâng cao nhận thức, giới thiệu rõ các tác hại và hướng dẫn để tự giải thoát."
      }
  ]
)

print(response.choices[0].message.content)