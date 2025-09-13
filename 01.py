# 01. 배열 정렬하기

def solution(arr):
    return sorted(arr)

def main():
    arr1 = [1, -5, 2, 4, 3]
    arr2 = [2, 1, 1, 3, 2, 5, 4]
    arr3 = [1, 6, 7]

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))
    print('case3 :', solution(arr3))

if __name__ == "__main__":
    main()