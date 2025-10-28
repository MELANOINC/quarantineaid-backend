from supabase import create_client, Client
import uuid, random

url = "https://mhnhfbdfjqnbdppuhken.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im1obmhmYmRmanFuYmRwcHVoa2VuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTYyMTExMTQsImV4cCI6MjA3MTc4NzExNH0.WjVeuZl4vgrnYxFOCG2_I5Q47Mil6nCQeyHpB_z8Bic"
supabase: Client = create_client(url, key)

for i in range(200):
    supabase.table("ai_conversations").insert({
        "id": str(uuid.uuid4()),
        "user_message": f"mensaje de prueba #{i}",
        "ai_response": f"respuesta simulada #{i}",
        "sentiment_score": random.uniform(-1, 1)
    }).execute()
