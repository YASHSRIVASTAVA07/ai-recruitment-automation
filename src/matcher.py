from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def score_candidate(resume_text, job_text):
    corpus = [resume_text, job_text]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf = vectorizer.fit_transform(corpus)
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])
    return similarity[0][0]
