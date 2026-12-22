def merge_user_scores(s1: dict, s2: dict) -> dict:
    natija={}
    for ism in s1:
        natija[ism]=s1[ism]
    for ism in s2:
        if ism in natija:
            natija[ism]+=s2[ism]
        else:
            natija[ism]=s2[ism]
    return natija

scores1 = {"Ali": 50, "Vali": 70}
scores2 = {"Ali": 30, "Sami": 90}
print(merge_user_scores(scores1,scores2))

# def merge_user_scores(s1: dict, s2: dict) -> dict:
#     ismlar = list(s1) + list(filter(lambda ism: ism not in s1, s2))
#     return dict(map(lambda ism: (ism, s1.get(ism, 0) + s2.get(ism, 0)), ismlar))

# scores1 = {"Ali": 50, "Vali": 70}
# scores2 = {"Ali": 30, "Sami": 90}
# print(merge_user_scores(scores1, scores2))