# 10. 괄호 회전하기

def solution(arr):
    count = 0
    for i in range(len(arr)):
        stack = []
        rotated_arr = arr[i:] + arr[:i]
        for char in rotated_arr:
            if char in ['(', '[', '{']: stack.append(char)
            if char in [')', ']', '}']:
                if len(stack) == 0:
                    stack.append('')
                    break
                if stack[-1] == '(' and char == ')' or stack[-1] == '[' and char == ']' or stack[-1] == '{' and char == '}':
                    stack.pop()
                else: break
        if len(stack) == 0: count += 1
    return count

def main():
    arr1 = '[](){}'
    arr2 = '}]()[{'
    arr3 = '[)(]'
    arr4 = '}}}'

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))
    print('case3 :', solution(arr3))
    print('case4 :', solution(arr4))

if __name__ == '__main__':
    main()