# 13. 크레인 인형 뽑기 게임

# moves대로 크레인 작동 후 사라진 인형의 갯수 반환
# 바구니에 담긴 인형이 2개 같은 인형이면 펑 사라짐
# board는 n*n (5<=n<=30)
# 0은 빈칸, 1~100은 인형의 종류
# moves는 특정 위치(x)에서 인형을 집고, 바구니에 가져다 넣는 동작임
def solution(board, moves):
    n = len(board) # 2차원 배열의 len() -> 행 수.
    board_stack = [[] for _ in range(n)]
    for row in board[::-1]:
        for i, stack in enumerate(board_stack):
            if row[i] != 0: stack.append(row[i])
    bascket_stack = []
    count = 0

    for move in moves:
        idx = move-1
        if len(board_stack[idx]) <= 0:
            continue
        dall = board_stack[idx].pop()
        if len(bascket_stack) <= 0 or bascket_stack[-1] != dall:
            bascket_stack.append(dall)
            continue
        if len(bascket_stack) > 0 and bascket_stack[-1] == dall:
            bascket_stack.pop()
            count += 2
    
    return count



def main():
    board = [[0,0,0,0,0], 
             [0,0,1,0,3], 
             [0,2,5,0,1], 
             [4,2,4,4,2], 
             [3,5,1,3,1]]
    moves = [1, 5, 3, 5, 1, 2, 1, 4]

    print('case1 :', solution(board, moves))

if __name__ == '__main__':
    main()