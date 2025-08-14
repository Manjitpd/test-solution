def average_score(data):
    dpt_sre = {}
    dpt_cnt = {}

    for temp in data:
        dpt = temp['department']
        sre = temp['score']

        if dpt not in dpt_sre:
           dpt_sre[dpt] = 0
           dpt_cnt[dpt]=  0

        dpt_sre[dpt] += sre
        dpt_cnt[dpt] += 1

    result  = {}
    for dpt in dpt_sre:
        result[dpt] = dpt_sre[dpt] / dpt_cnt[dpt]
    return result    
