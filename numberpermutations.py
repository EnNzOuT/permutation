#Номер перестановки
from math import factorial
def duplication(s):
    return sorted(set(j for j in s if s.count(j)>1))
def wordnumber(letters,word):
    c=0
    letters=sorted(letters)
    for i in range(len(word)):
        c+=(letters.index(word[i]))*factorial(len(word)-i-1)
        letters.remove(word[i])
    return c
def numbword(alphabet, number):
    wordnum=""
    alphabet=sorted(alphabet)
    for i in range(len(alphabet),0,-1):   
        ind=number//factorial(i-1)
        wordnum+=alphabet[ind]
        alphabet.remove(alphabet[ind])
        number%=factorial(i-1)
    return wordnum
print("Выберите часть задания (1-слово в номер)(2-номер в слово)")
flag=0
try: 
    ch=int(input())
except ValueError:
    print("Ошибка: нужно ввести целое число")
    flag=1
if flag==0 and ch==1:
    print("Напишите алфавит без пробелов")
    letters=input().strip()
    print("Напишите слово")
    word=input().strip()
    dupl=duplication(letters)
    dubl=duplication(word)
    if len(letters)<1:
        print("Ошибка: перестановок не может быть, нет букв в алфавите")
        flag=1
    elif dupl:
            print("Ошибка: символы в алфавите не должны повторяться:",",".join(dupl))
            flag=1
    elif dubl:
        print("Ошибка: символы в слове не должны повторяться:",",".join(dubl))
        flag=1
    elif sorted(word)!=sorted(letters):
        print("Ошибка: буквы в слове и алфавите должны совпадать, не совпадают буквы")
        bigger=sorted(set(word)-set(sorted(letters)))
        less=sorted(set(letters)-set(sorted(word)))
        if bigger:
            print("Буквы, которых нет в алфавите:",",".join(bigger))
        if less:
            print("В слове отсутствуют буквы:", ",".join(less))

        flag=1
    if flag==0:
        n=wordnumber(letters,word)
        print(n)
elif flag==0 and ch==2:
    print("Напишите алфавит без пробелов")
    alphabet=input().strip()
    dupl=duplication(alphabet)
    if len(alphabet)<1:
        print("Ошибка: перестановок не может быть, нет букв в алфавите")
    elif dupl:
        print("Ошибка: символы в алфавите не должны повторяться",",".join(dupl))
    else:
        print(f"Напишите номер перестановки от 0 до {factorial(len(alphabet)) - 1}")
        try:
            number=int(input())
        except ValueError:
            print("Ошибка: нужно ввести целое число")
        else:
            if number<0 or number>=factorial(len(alphabet)):    
                print(f"Ошибка: перестановки с номером {number} не существует, допустимы номера от 0 до {factorial(len(alphabet)) - 1}")
            else:
                print(numbword(alphabet,number))
elif flag==0:
    print("Ошибка: неверно выбрана часть задания")
