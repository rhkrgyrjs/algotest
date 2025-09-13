# 02. 배열 제어하기

def solution(arr):
    return sorted(list(set(arr)), reverse=True)

def main():
    arr1 = [4, 2, 2, 1, 3, 4]
    arr2 = [2, 1, 1, 3, 2, 5, 4]

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))

if __name__ == '__main__':
    main()