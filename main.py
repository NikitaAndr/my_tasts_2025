def dif(sp: list) -> tuple[list, list]:
    med = len(sp) // 2
    return sp[:med], sp[med:]

def merge(sp1: list, sp2: list) -> list:
    sp_rez = []
    i, j = 0, 0
    while i < len(sp1) and j < len(sp2):
        if sp1[i] < sp2[j]:
            sp_rez.append(sp1[i])
            i += 1
        else:
            sp_rez.append(sp2[j])
            j += 1
    sp_rez += sp1[i:]
    sp_rez += sp2[j:]
    return sp_rez


def sort_merge(sp: list) -> list:
    if len(sp) == 1:
        return sp
    if len(sp) == 2:
        return sp if sp[0] < sp[1] else sp[::-1]
    med = len(sp) // 2
    sp1 = sort_merge(sp[:med])
    sp2 = sort_merge(sp[med:])
    return merge(sp1, sp2)
    



q = [11, 22, 3, 5343, 234, 2]
print(sort_merge(q))