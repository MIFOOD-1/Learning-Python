def countLines(object):
    with open(object) as file:
        return len(file.readlines())



def countChars(object):
    return len(open(object).read())


def test(object):
    res={}
    res['countLines'] = countLines(object)
    res['countChars'] = countChars(object)
    return res