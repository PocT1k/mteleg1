import telebot
#from telebot import types
import sys
#import os
import random
import datetime, time
from config import settings

bot = telebot.TeleBot(settings['token'], parse_mode=None)
# bot = telebot.TeleBot("5009689418:AAFZlrmVYvvXRmZ08ITzwLsZth96bLtNCUY", parse_mode=None)
pyt='C:\\Users\\novik\\PycharmProjects\\teleg1\\Textovy\\'

'logsBM'
def savelogsMB(l,date,idD,mes):
	if l=='Гi':
		log=str(l)+''+str(date)+'  T '+str(idD)+'  >>  '+str(mes)
	else:
		log=str(l)+''+str(date)+'  T '+str(idD)+'  <<  '+str(mes)#+'\n'
	print(log, end='\n')  # sep=' ' end='\n'
	with open(str(pyt)+'Logs\\'+'logsBM.txt','a') as logs:  # encoding='utf-8'
		logs.write('\n' + log)  # logs.close()
def Tdati1(idD,mes):
	date=datetime.datetime.now()
	savelogsMB('Гi',date,idD,mes)
def Tdati2(idD,mes):
	date = datetime.datetime.now()
	savelogsMB('Lo',date,idD,mes)

'start'
with open(str(pyt)+'Lists\\'+'TPClistMB.txt','r') as TPClist:
	TPClistPer=TPClist.read()
def NameCheckInDataLDef(idD):
	NameCheckInDataA=NameCheckInDataB=0  # in TPClistPer/ in Players
	if (' '+idD+' ')in(TPClistPer):
		return 1
	else:
		return 0
def NameCheckInDataPDef(idD):
	try:
		NameCheckInDataF=open(str(pyt)+'Players\\'+str(idD)+'.txt')
		return 1
	except:
		return 0
startmesNach='Привет!\nЯ - Бот-Москвы\nЧтобы начать мной пользоваться надо привязять свой аккаунт майнкрафт ко мне\nКак ты это хочешь сделать?'
startmesAgain='Привет!\nЯ - Бот-Москвы\nПохоже, что ты уже привизал свой аккаунт к боту, так что тебе уже всё доступно!\n/help - если что-то искал'
@bot.message_handler(commands=['start'])
def welcome(message):
	Tdati1(message.from_user.id,message.text)
	if   NameCheckInDataLDef(str(message.from_user.id))==1:
		bot.send_message(message.chat.id, startmesAgain)
		Tdati2(message.from_user.id, 'startmesAgain1')
	elif NameCheckInDataLDef(str(message.from_user.id))==0:
		bot.send_message(message.chat.id, startmesNach)
		Tdati2(message.from_user.id, 'startmesNach4')
		bot.register_next_step_handler(message, welcomeNick)
def welcomeNick(message):
	Tdati1(message.from_user.id, message.text)
	bot.send_message(message.chat.id, '...')
	Tdati2(message.from_user.id, 'welcomeNick')

'help'
helpmes='/help - Данное меню\n/time - Время (выделяется в логах)\nНу пока по обычным командам вроде всё'
@bot.message_handler(commands=['help'])
def helping(message):
	Tdati1(message.from_user.id,message.text)
	bot.send_message(message.chat.id, helpmes)
	Tdati2(message.from_user.id,'helpmes')

'time'
@bot.message_handler(commands=['time'])
def date(message):
	Tdati1(message.from_user.id,message.text)
	bot.reply_to(message, str(datetime.datetime.now())+'  id: '+str(message.from_user.id))
	Tdati2(message.from_user.id,'\033[1m'+'datetime'+'\033[0m')

name=''
sname=''
age=0
'op'
consolemes='Как зовут?'  # 'enter pass'
@bot.message_handler(commands=['op'])
def enterOper(message):
	Tdati1(message.from_user.id,message.text)
	bot.reply_to(message,consolemes)
	bot.register_next_step_handler(message,RN)
	#bot.reply_to(message, consolemes)
	Tdati2(message.from_user.id,'opmes')
def RN(message):
	global name
	name=message.text
	print(name)
	bot.send_message(message.chat.id, 'Какая фамилия?')
	bot.register_next_step_handler(message, RSN)
def RSN(message):
	global sname
	sname=message.text
	print(sname)
	bot.send_message(message.chat.id, 'Сколько лет?'+str(name))
#	bot.register_next_step_handler(message, RSN)

'Текстовые ответы'
def txtanswe(mes):
	sl = random.randint(1,2)  # sl=random.random()
	if mes[0]=='/':
		if sl==1:
			return ('Команда не найдена\nПропиши лучше /help 1')
		else:
			return ('Такой команды нет\nДля помощи напиши /help 2')
	if sl==1:
		return('Я нифига не понял...\nПосмотреть что и как /help 3')
	elif sl==2:
		return('Нене, мне непонятно\nОснавная инфа вот тут /help 4')
@bot.message_handler(func=lambda m:True)
def texto_answer(message):
	Tdati1(message.from_user.id,message.text)
	if ('Привет' == message.text)or('привет' == message.text)or('Дарова' == message.text)or('дарова' == message.text)or('Дороу' == message.text)or('дороу' == message.text):
		bot.reply_to(message, 'Уже вроде здаровались)')
		Tdati2(message.from_user.id,'Уже вроде здаровались)')
	elif ('Здарова'== message.text)or('здарова' == message.text):
		bot.reply_to(message, 'Снова салам, брат!')
		Tdati2(message.from_user.id,'Снова салам, брат!')
	elif ('Здравствуйте' == message.text)or('здравствуйте' == message.text):
		bot.reply_to(message, 'Штош. Здравствуйте снова')
		Tdati2(message.from_user.id,'Штош. Здравствуйте снова')
	elif ('Хай' == message.text)or('хай' == message.text):
		bot.reply_to(message, 'ю хай, с вами Бот-Москвы!')
		Tdati2(message.from_user.id,'ю хай, с вами Бот-Москвы!')
	elif ('Hi' == message.text)or('hi' == message.text)or('Hello' == message.text)or('hello' == message.text)or('Hey' == message.text)or('hey' == message.text):
		bot.reply_to(message, 'Da zdorovalis yje')
		Tdati2(message.from_user.id,'Da zdorovalis yje')
	elif ('Иди нахуй' in message.text[:18])or('иди нахуй' in message.text[:18])or('Иди нахер' in message.text[:18])or('иди нахер' in message.text[:18])or('Нахуй иди' in message.text[:18])or('нахуй иди' in message.text[:18])or('Нахер иди' in message.text[:18])or('нахер иди' in message.text[:18])or('Иди ты нахуй' in message.text[:22])or('иди ты нахуй' in message.text[:22])or('Иди ты нахер' in message.text[:22])or('иди ты нахер' in message.text[:22]):
		bot.reply_to(message, 'Сам иди')
		Tdati2(message.from_user.id,'Сам иди')
	elif ('Слава Украине!' == message.text)or('слава Украине!' == message.text)or('Слава украине!' == message.text)or('слава украине!' == message.text)or('Слава Украине' == message.text)or('слава Украине' == message.text)or('Слава украине' == message.text)or('слава украине' == message.text):
		bot.reply_to(message, 'Героям слава!')
		Tdati2(message.from_user.id,'Героям слава!')
	elif ('1000-7' == message.text):
		bot.reply_to(message, 'Я умер, прости')
		Tdati2(message.from_user.id,'Я умер, прости')
	else:
		ish_txtanswe=txtanswe(message.text)
		bot.reply_to(message, ish_txtanswe[:-2])
		Tdati2(message.from_user.id,'Текст_'+ish_txtanswe[-1])

time.sleep(0)
print('start \u0007')  # \a
with open(str(pyt)+'Logs\\'+'logsBM.txt','a') as logs:
	logs.write('\n\n/Start ------- ' + str(datetime.datetime.now()) + ' ------- \\')
bot.polling()
with open(str(pyt)+'Logs\\'+'logsBM.txt','a') as logs:
	logs.write('\n\\End   ------- ' + str(datetime.datetime.now()) + ' ------- /')
sys.exit('end')
