# 07. 방문 길이

def solution(dirs):
    x = 0
    y = 0
    path = []

    for i in range(len(dirs)):
        old_x = x
        old_y = y
        if dirs[i] == 'U':
            if y+1 <= 5: y += 1
            else: continue
        if dirs[i] == 'D':
            if y-1 >= -5: y -= 1
            else: continue
        if dirs[i] == 'L':
            if x-1 >= -5: x -= 1
            else: continue
        if dirs[i] == 'R':
            if x+1 <= 5: x += 1
            else: continue
        path.append(str(old_x)+str(old_y)+str(x)+str(y))
        path.append(str(x)+str(y)+str(old_x)+str(old_y))
    
    return len(set(path))/2

def main():
    dirs1 = 'ULURRDLLU'
    dirs2 = 'LULLLLLLU'

    print('case1 :', solution(dirs1))
    print('case2 :', solution(dirs2))

if __name__ == '__main__':
    main()