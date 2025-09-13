# 05. 행렬의 곱셈

def solution(arr1, arr2):
    r1, c1 = len(arr1), len(arr1[0])
    r2, c2 = len(arr2), len(arr2[0])

    ret = [[0] * c2 for _ in range(r1)]

    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                ret[i][j] += arr1[i][k] * arr2[k][j]
    
    return ret

def main():
    arr11, arr12 = [[1,4], [3,2], [4,1]], [[3,3], [3,3]]
    arr21, arr22 = [[2,3,2], [4,2,4], [3,1,4]], [[5,4,3], [2,4,1], [3,1,1]]

    print('case1 :', solution(arr11, arr12))
    print('case2 :', solution(arr21, arr22))

if __name__ == '__main__':
    main()