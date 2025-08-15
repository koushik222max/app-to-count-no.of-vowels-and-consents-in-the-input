def vowels(a):
    k=''
    for i in a:
        if i.lower() in('b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z',' ','.'):
            pass

        else:
            k+=i

    return f'The no.of vowels in the given name : {len(k)}'

def consonents(a):
    r=''
    for i in a:
        if i.lower() in  ('a','e','i','o','u',' ','.'):
            pass
        else:
            r+=i
    return f'The no.of consonents in the given name : {len(r)}'

a=input('Enter the name:')

result1=vowels(a)
result2=consonents(a)
print(result1)
print(result2)
            
        
            




               
