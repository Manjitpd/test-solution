def high_score(response):
    rst = []

    for std in response["data"]:
        score = std["score"]
        name = std["name"]


        if score > 87:
            rst.append(name)

    return rst        