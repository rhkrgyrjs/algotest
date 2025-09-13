# 06. 실패율
# 실패율 : <스테이지 도달, 클리어 X> / <스테이지 도달>

# stages에서 N+1은 N까지 클리어(즉, 전부 클리어)했다는 뜻
# 실패율이 높은 스테이지부터 내림차순 스테이지 번호
# 실패율이 같은 스테이지라면 오름차순
# 스테이지 도달 유저 없다면 실패율은 0
def solution(n, stages):
    # 1. 스테이지별 실패율 구하기
    failper = [0] * n
    for stage in range(n):
        chal_user = 0
        clear_user = 0
        for user_stage in stages:
            if user_stage >= stage+1: # 도달한 유저 수
                chal_user += 1
            if user_stage > stage+1: # 클리어한 유저 수
                clear_user += 1
        failper[stage] = chal_user / clear_user if clear_user != 0 else 0
    
    # 2. 실패울 정렬
    fail_dict = {}
    for i in range(n):
        if failper[i] not in fail_dict.keys():
            fail_dict[failper[i]] = []
        fail_dict[failper[i]].append(i+1)
    
    # 3. 리턴할 배열 정렬
    ret = []
    if 0 in fail_dict.keys():
        ret += sorted(fail_dict[0], reverse=False)
    for key in sorted(fail_dict.keys(), reverse=True):
        if key != 0:
            ret += sorted(fail_dict[key], reverse=False)
    
    return ret

def main():
    n1, stages1 = 5, [2, 1, 2, 6, 2, 4, 3, 3]
    n2, stages2 = 4, [4, 4, 4, 4, 4]

    print('case1 :', solution(n1, stages1))
    print('case2 :', solution(n2, stages2))

if __name__ == '__main__':
    main()

