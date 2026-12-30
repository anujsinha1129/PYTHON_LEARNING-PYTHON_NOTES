sentence=input("Enter a sentence: ")
clean=""
for ch in sentence:
    if ch.isalpha() or ch.isspace():
        clean+=ch
words=clean.lower().split()
dic={}
for word in words:
    if word in dic:
        dic[word]+=1
    else:
        dic[word]=1
sorted_dic=sorted(dic)
for word in sorted_dic:
    print(word, dic[word])

