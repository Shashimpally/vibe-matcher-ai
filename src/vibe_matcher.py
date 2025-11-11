from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

def vibe_matcher(df, query_embedding, top_n=3):
    sims = []
    for i, row in df.iterrows():
        sim = cosine_similarity([query_embedding], [row["embedding"]])[0][0]
        sims.append(sim)
    df["similarity"] = sims
    top = df.sort_values(by="similarity", ascending=False).head(top_n)
    
    if top["similarity"].max() < 0.3:
        return "No strong match found. Try refining your vibe!"
    
    return top[["name", "desc", "similarity"]]
