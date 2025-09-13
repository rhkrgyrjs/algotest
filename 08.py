# 08. 괄호 짝 맞추기

# 굳이 배열 선언할 필요 없음
def solution(arr):
    stack = 0
    for i in range(len(arr)):
        if arr[i] == '(':
            stack += 1
        if arr[i] == ')':
            if stack > 0: stack -= 1
            else: return False
    if stack == 0: return True
    else: return False

def main():
    arr1 = '(())()'
    arr2 = '((())()'

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))

if __name__ == '__main__':
    main()