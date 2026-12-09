def find_anagrams(word, candidates):
    res = []

    for candidate in candidates:
        if sorted(word.lower()) == sorted(candidate.lower()) and word.lower() != candidate.lower():
            res.append(candidate)


    return res
