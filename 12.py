# 12. 주식 가격

# 어떻게 O(n)을 달성할 것인가?
# 한 입력당 연산 횟수를 n의 1차항으로 표현할 수 있다면 O(n)으로 본다고 함
def solution(arr):
    # 스택에 넣을 정보 : 인덱스
    # 인덱스로 가격 조회 -> O(1)
    # 스택에 인덱스을 넣기 전
    # - 인덱스로 stack[-1]을 pop하며 for의 i와 비교해 올랐는지 떨어졌는지 추적하는 방식으로 하면 될 듯?
        stack = []
        ret = [0] * len(arr)
        for i in range(len(arr)):
            if len(stack) == 0 or arr[stack[-1]] <= arr[i]:
                stack.append(i)
                continue
            while len(stack) > 0 and arr[stack[-1]] > arr[i]:
                idx = stack.pop()
                ret[idx] = i-idx
            stack.append(i)
        while len(stack) > 0:
            idx = stack.pop()
            ret[idx] = (len(arr)-1)-idx # 인덱스는 0부터
        return ret

def main():
    arr1 = [1, 2, 3, 2, 3]

    print('case1 :', solution(arr1))

if __name__ == '__main__':
    main()