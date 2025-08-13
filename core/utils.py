import math

CATEGORIES = ["Matematika", "Mantiq", "Ijod", "Muloqot", "Liderlik"]

def cosine_similarity(a, b):
    num = sum(x*y for x,y in zip(a,b))
    den = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
    return (num/den) if den else 0.0

def rank_careers(user_vec, careers):
    ranked = []
    for c in careers:
        cvec = [c.vec_matematika, c.vec_mantiq, c.vec_ijod, c.vec_muloqot, c.vec_liderlik]
        sim = cosine_similarity(user_vec, cvec)
        ranked.append((sim, c))
    ranked.sort(key=lambda x: x[0], reverse=True)
    return ranked
