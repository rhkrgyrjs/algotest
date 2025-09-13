# 04. 모의고사

def solution(answer):
    n1 = [1, 2, 3, 4, 5]
    n2 = [2, 1, 2, 3, 2, 4, 2, 5]
    n3 = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    
    count = [0, 0, 0]
    ret = []
    win = 0

    for i in range(len(answer)):
        if n1[i%len(n1)] == answer[i]:
            count[0] += 1
        if n2[i%len(n2)] == answer[i]:
            count[1] += 1
        if n3[i%len(n3)] == answer[i]:
            count[2] += 1
    
    for i in range(len(count)):
        if win <= count[i]:
            ret.append(i+1)
            win = count[i]
    
    return ret

def main():
    arr1 = [1, 2, 3, 4, 5]
    arr2 = [1, 3, 2, 4, 2]

    print('case1 :', solution(arr1))
    print('case2 :', solution(arr2))

if __name__ == '__main__':
    main()