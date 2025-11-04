# table - созданный файл который хранит таблицу acii
from task.table import table
lst = [44, 80, 121, 116, 104, 111, 110, 32, 1087, 1088, 1080, 1074, 1110, 1090, 33, 33, 33]
sentence = ''
for i in lst:
    sentence += table[i]

print(sentence)