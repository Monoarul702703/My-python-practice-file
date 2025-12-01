while True:
    import time
    prompt= input('>> ').lower().strip().split()

    if prompt[0]=="echo":
        print(''.join(prompt[1:]))
    
    elif prompt[0]=="print":
        print(''.join(prompt[1:]))
    
    elif prompt[0]=="loop":
        for i in prompt[1:]:
            print(i)
    
    
    elif prompt=="time":
        print(time.time())
        break
 
    else:
        print('Syntax error!')