"""Test real semantic embeddings"""
from sentence_transformers import SentenceTransformer
import numpy as np

print("Loading sentence-transformers model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# Test semantic similarity
text1 = "payment invoice"
text2 = "billing document"
text3 = "weather report"

print("\nGenerating embeddings...")
emb1 = model.encode(text1)
emb2 = model.encode(text2)
emb3 = model.encode(text3)

# Calculate cosine similarities
sim12 = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
sim13 = np.dot(emb1, emb3) / (np.linalg.norm(emb1) * np.linalg.norm(emb3))

print(f"\n{'='*60}")
print(f"✅ Embedding dimension: {len(emb1)}")
print(f"✅ Embedding sample (first 5 values): {emb1[:5]}")
print(f"\n📊 Semantic Similarity Tests:")
print(f"   '{text1}' vs '{text2}': {sim12:.4f}")
print(f"   '{text1}' vs '{text3}': {sim13:.4f}")
print(f"\n🎯 Result: {'✅ WORKING - Real semantic intelligence!' if sim12 > 0.6 and sim13 < 0.4 else '❌ FAILED - Not working properly'}")
print(f"{'='*60}")

# Test deterministic behavior
emb1_repeat = model.encode(text1)
is_deterministic = np.allclose(emb1, emb1_repeat)
print(f"\n🔄 Deterministic test: {'✅ PASS' if is_deterministic else '❌ FAIL'}")
print(f"   Same text produces same embeddings: {is_deterministic}")
