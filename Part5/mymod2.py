def countLines(object):
    with open(object) as file:
        return len(file.readlines())



def countChars(object):
    with open(object) as file:
        return len(file.read())


def test(object):
    res={}
    res['countLines'] = countLines(object)
    res['countChars'] = countChars(object)
    return res


if __name__ == '__main__':
   print(test(r'C:\Users\elinb\Desktop\Lesson\Part5\mymod2.py'))