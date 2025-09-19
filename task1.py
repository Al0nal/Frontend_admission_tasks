def isAllow(s):
    stack = []
    pair = {")":"(", "}":"{", "]":"["}
    for smb in s:
        if smb in pair.values():
            stack.append(smb)
        elif smb in pair:
            if len(stack) == 0 or stack.pop() != pair[smb]:
                return False
    return len(stack) == 0
s = "()[]{}"
print(isAllow(s))
