# 03. 두 개 뽑아서 더하기

def solution(arr):
    ret = []
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            ret.append(arr[i] + arr[j])
    return sorted(list(set(ret)))

def main():
    arr1 = [2, 1, 3, 4, 1]
    arr2 = [5, 0, 2, 7]

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))

if __name__ == "__main__":
    main()