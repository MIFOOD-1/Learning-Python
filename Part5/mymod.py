def countLines(object):
    count = 0
    file = open(object)
    for line in file:
        count += 1
    file.close()
    return count


def countChars(object):
    count = 0
    file = open(object)
    for line in file:
        count += len(line)
    file.close()
    return count


def test(object):
    res={}
    res['countLines'] = countLines(object)
    res['countChars'] = countChars(object)
    return res