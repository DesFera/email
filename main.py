from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()
msg = MIMEMultipart()
msg["From"] = "f89267900316@yandex.ru"
msg["To"] = "f89267900316@yandex.ru"
msg["Subject"] = "Немощное письмо"
finished_modules = ['Python введение', 'Python введение. Продолжение']
current_modules = ['Основы Python', 'WEB разработка (HTML/CSS)', 'GitHub', 'Командная строка']
time = "1 месяц"
if finished_modules == None:
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {current_modules}. Пока что я улучшаю свои навыки и узнаю много нового!"
else:
    text = f"Привет я, я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {finished_modules}! Сейчас я работаю над модулями {current_modules}. Обучение мне нравится, я получил море знаний!"
msg.attach(MIMEText(text, "plain"))
server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
password = os.getenv("PASSWORD")
server.login(msg["From"], password)
server.sendmail(msg["From"], msg["To"], msg.as_string())
server.quit()