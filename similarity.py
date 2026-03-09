from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, job_text):

    documents = [resume_text, job_text]

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(documents)

    similarity_score = cosine_similarity(matrix[0], matrix[1])

    return similarity_score[0][0]