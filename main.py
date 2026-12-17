import time as t

def num_block(n: int):
    w = 0
    for i in range(1, 317, 2):
        if n <= i**2:
            w = i
            break
        else:
            continue

    block: list[list[int]] = []
    for i in range(w):
        block.append([])
        for _ in range(w):
            block[i].append(0)

    r = (w-1)//2
    c = (w-1)//2

    num = 2
    step = 1
    d = 0
    loc = (0, 0)

    block[r][c] = 1

    dirs = [
       (0,1), # right
       (-1,0), # up
       (0, -1), # left
       (1, 0), # down
    ]

    while num <= w**2:
        for _ in range(2):
            dr, dc = dirs[d]

            for _ in range(step):
                r += dr
                c += dc

                if 0 <= r < n and 0 <= c < n:
                    block[r][c] = num
                    num += 1

                    if num - 1 == n:
                        loc = (r, c)

                if num > w**2:
                    break

            d = (d+1) % 4

            if num > w**2:
                break

        step += 1

    return [block, w, loc]


def give_path(n):
    [block, w, loc] = num_block(n)

    r_path = []

    if loc[0] <= w//2 and loc[1] <= w//2:
        for i in range(0, abs(w//2 - loc[0]) + 1):
            r_path.append(block[loc[0]+i][loc[1]])

            if loc[0]+i == w//2:
                break
            
        for j in range(1, abs(w//2 - loc[1]) + 1):
            r_path.append(block[w//2][loc[1]+j])
            
            if loc[1]+j == w//2:
                break
            
    elif loc[0] >= w//2 and loc[1] <= w//2:
        for i in range(0, abs(w//2 - loc[0]) + 1):
            r_path.append(block[loc[0]-i][loc[1]])
            
            if loc[0]-i == w//2:
                break
            
        for j in range(1, abs(w//2 - loc[1]) + 1):
            r_path.append(block[w//2][loc[1]+j])
            
            if loc[1]+j == w//2:
                break
            
    elif loc[0] <= w//2 and loc[1] >= w//2:
        for i in range(0, abs(w//2 - loc[0]) + 1):
            r_path.append(block[loc[0]+i][loc[1]])
            
            if loc[0]+i == w//2:
                break
            
        for j in range(1, abs(w//2 - loc[1]) + 1):
            r_path.append(block[w//2][loc[1]-j])
            
            if loc[1]-j == w//2:
                break
            
    elif loc[0] >= w//2 and loc[1] >= w//2:
        for i in range(0, abs(w//2 - loc[0]) + 1):
            r_path.append(block[loc[0]-i][loc[1]])
            
            if loc[0]-i == w//2:
                break
            
        for j in range(1, abs(w//2 - loc[1]) + 1):
            r_path.append(block[w//2][loc[1]-j])
            
            if loc[1]-j == w//2:
                break

    r = ""
    for i in r_path:
        r += f"{str(i)} "
            

    return [block, loc, r_path, r]


    
            
while True:
    n = input()

    if n == 'exit':
        break
    

    s_time = t.time()
    res = give_path(int(n))

    print("\n\nBlock: \n")
    for i in res[0]:
        print(i)

    print(f"\nInitial point: {res[1]}\n\nRoute taken: {res[3]}\t({res[2]})\n\n")
    print(f"Took {t.time() - s_time}s to complete.")