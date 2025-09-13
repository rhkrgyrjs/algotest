# 09. 십진수를 이진수로 변환하기

def solution(dec):
    stack = []
    reg = dec
    while True:
        stack.append(str(reg%2))
        reg = reg//2
        if reg == 0:
            break
    ret = ''
    while True:
        if len(stack) > 0: ret += stack.pop()
        else: break
    return ret

def main():
    dec1 = 10
    dec2 = 27
    dec3 = 12345

    print('case1 :', solution(dec1))
    print('case2 :', solution(dec2))
    print('case3 :', solution(dec3))

if __name__ == '__main__':
    main()