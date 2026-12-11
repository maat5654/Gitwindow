# import os
# os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = "G:/Users/Мортиэлла/Desktop/quiz/.venv/Lib/site-packages/PyQt5/Qt5/plugins"
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QRadioButton, QPushButton, QVBoxLayout, QHBoxLayout, QGroupBox, QButtonGroup
from random import shuffle, randint
class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 =  wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
question_list = list() 
question_list.append(Question('Государственный язык Бразилии', 'Португальский', 'Итальянский', 'Испанский', 'Бразильский'))
question_list.append(Question('Кто пленил Эрешкигаль?', 'Иштар', 'Шамаш', 'Кингу', 'Тиамат'))
question_list.append(Question('Сколько обликов у богини Кали', '9', '7', '4', '10'))
question_list.append(Question('Сколько детей у Локи?', '5', '7', '63', '50'))
question_list.append(Question('Сколько копыт у коня Слейпнира?', '8', '7', '4', '2'))
question_list.append(Question('Кто охраняет радужный мост?', 'Хеймдалль', 'Тор', 'Один', 'Локи'))
question_list.append(Question('Кто притащил все плюшки к Асам?', 'Локи', 'Тор', 'Один', 'Фригг'))
question_list.append(Question('Как звали бога солнца в Древнем Египте?', 'Ра', 'Маат', 'Осирис', 'Анубис'))
question_list.append(Question('Кто богиня справедливость в Древнем Египте?', 'Маат', 'Исфет', 'Ра', 'Тот'))
question_list.append(Question('Что такое Исфет/Асфет?', 'Понятие хаоса', 'Бог загробного царства', 'Священный амулет', 'Имя фараона'))
app = QApplication([])
window = QWidget()
window.total = 0
window.score = 0
window.resize(500, 350)
window.setWindowTitle('Memory Card')
questionlb = QLabel('Какой национальности не существует?')
answer = QPushButton('Ответить')
radiio = QGroupBox('Варианты ответов')
btn = QRadioButton('Энцы')
btn2 = QRadioButton('Чулымцы')
btn3 = QRadioButton('Смурфы')
btn4 = QRadioButton('Алеуты')
mainbtn = QButtonGroup()
mainbtn.addButton(btn)
mainbtn.addButton(btn2)
mainbtn.addButton(btn3)
mainbtn.addButton(btn4)
hline = QHBoxLayout()
vline1 = QVBoxLayout()
vline2 = QVBoxLayout()
vline1.addWidget(btn)
vline1.addWidget(btn2)
vline2.addWidget(btn3)
vline2.addWidget(btn4)
hline.addLayout(vline1)
hline.addLayout(vline2)
radiio.setLayout(hline)
ridiio = QGroupBox('Результат теста')
rezult = QLabel('Правильно/Неправильно')
right = QLabel('Правильный ответ')
layout = QVBoxLayout()
layout.addWidget(rezult, alignment = Qt.AlignLeft)
layout.addWidget(right, alignment = Qt.AlignCenter)
ridiio.setLayout(layout)
hline1 = QHBoxLayout()
hline2 = QHBoxLayout()
hline3 = QHBoxLayout()
hline1.addWidget(questionlb, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
hline2.addWidget(radiio)
hline2.addWidget(ridiio)
hline3.addStretch(1)
hline3.addWidget(answer, stretch = 2)
hline3.addStretch(1)
mainline = QVBoxLayout()
mainline.addLayout(hline1, stretch = 2)
mainline.addLayout(hline2, stretch = 8)
mainline.addStretch(1)
mainline.addLayout(hline3, stretch = 1)
mainline.addStretch(1)
mainline.setSpacing(5)
window.setLayout(mainline)
ridiio.hide()
def show_result():
    radiio.hide()
    ridiio.show()
    answer.setText('Следующий вопрос')

def show_question():
    ridiio.hide()
    radiio.show()
    answer.setText('Ответить')
    mainbtn.setExclusive(False)
    btn.setChecked(False)
    btn2.setChecked(False)
    btn3.setChecked(False)
    btn4.setChecked(False)
    mainbtn.setExclusive(True)

answers = [btn, btn2, btn3, btn4]

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    questionlb.setText(q.question)
    right.setText(q.right_answer)
    show_question()

def check_answer():
    if answers[0].isChecked():
        rezult.setText('Правильно')
        window.score += 1
    else:
        rezult.setText('Неверно')
    show_result()
    print('Статистика')
    print('Всего вопросов:', window.total)
    print('Правильных ответов:', window.score)
    print('Рейтинг:', (window.score/ window.total)* 100)

def next_question():
    window.total += 1
    print('Статистика')
    print('Всего вопросов:', window.total)
    print('Правильных ответов:', window.score)
    cur_question = randint(0, len(question_list) - 1)
    ask(question_list[cur_question])


def start_test():
    if answer.text() == 'Ответить':
        check_answer()
    else:
        next_question()
next_question()
answer.clicked.connect(start_test)
window.show()
app.exec_()