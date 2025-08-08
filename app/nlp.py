from transformers import pipeline
from sentence_transformers import SentenceTransformer, util


# ✅ GPT-Neo for creative text generation
story_gen = pipeline(
    "text-generation",
    model="EleutherAI/gpt-neo-125M",  # use 1.3B if you have enough RAM/GPU
    device_map="auto"
)


# ✅ Embedding model for recommendations
embedder = SentenceTransformer("all-MiniLM-L6-v2")


def summarize_text(text: str):
    """Generate a short summary using GPT-Neo"""
    prompt = f"Summarize the following text in 3-4 sentences:\n{text}\nSummary:"
    result = story_gen(prompt, max_length=120, do_sample=True, temperature=0.7)
    return result[0]['generated_text'].replace(prompt, "").strip()


def generate_questions(text: str, num_questions=5):
    """Generate quiz questions using GPT-Neo"""
    prompt = f"Generate {num_questions} quiz questions based on the following text:\n{text}\nQuestions:"
    result = story_gen(prompt, max_length=150, do_sample=True, temperature=0.8)
    questions_block = result[0]['generated_text'].replace(prompt, "").strip()
    return [q.strip() for q in questions_block.split("\n") if q.strip()]


def recommend_lessons(user_vector, lessons):
    lesson_vectors = embedder.encode(lessons, convert_to_tensor=True)
    scores = util.pytorch_cos_sim(user_vector, lesson_vectors)[0]
    ranked = sorted(zip(lessons, scores), key=lambda x: x[1], reverse=True)
    return [l for l, _ in ranked[:5]]


def get_next_lesson(user_progress, lessons):
    """Simple adaptive logic based on mastery score"""
    if user_progress['score'] < 50:
        return lessons['easy']
    elif 50 <= user_progress['score'] < 80:
        return lessons['medium']
    else:
        return lessons['hard']


def adjust_quiz_difficulty(last_score):
    if last_score < 50:
        return "easy"
    elif last_score < 80:
        return "medium"
    return "hard"


