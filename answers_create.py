def create_answers(inputs_cnt, ops):
    answers = []
    if inputs_cnt == 2:
        cnt = 0
        for i in [False, True]:
            for j in [False, True]:
                answers.append([])
                answers[cnt].append(i)
                answers[cnt].append(j)
                for op in ops:
                    if op.split()[0] == 'not':
                        answers[cnt].append(not answers[cnt][int(op.split()[1])])
                    if op.split()[0] == 'and':
                        answers[cnt].append(answers[cnt][int(op.split()[1])] and answers[cnt][int(op.split()[2])])
                    if op.split()[0] == 'or':
                        answers[cnt].append(answers[cnt][int(op.split()[1])] or answers[cnt][int(op.split()[2])])
                cnt += 1
    else:
        cnt = 0
        for i in [False, True]:
            for j in [False, True]:
                for k in [False, True]:
                    answers.append([])
                    answers[cnt].append(i)
                    answers[cnt].append(j)
                    answers[cnt].append(k)
                    for op in ops:
                        if op.split()[0] == 'not':
                            answers[cnt].append(not answers[cnt][int(op.split()[1])])
                        if op.split()[0] == 'and':
                            answers[cnt].append(answers[cnt][int(op.split()[1])] and answers[cnt][int(op.split()[2])])
                        if op.split()[0] == 'or':
                            answers[cnt].append(answers[cnt][int(op.split()[1])] or answers[cnt][int(op.split()[2])])
                    cnt += 1
    return answers