# 11. 짝지어 제거하기

def solution(arr):
    stack = []
    for char in arr:
        if len(stack) > 0 and stack[-1] == char: stack.pop()
        else: stack.append(char)
    return 1 if len(stack) == 0 else 0

def main():
    arr1 = "baabaa"
    arr2 = "cdcd"

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))

if __name__ == '__main__':
    main()