import telebot  # import (استيراد): جلب مكتبة خارجية لاستخدامها في الكود.
import random   # import (استيراد): مكتبة لتوليد أرقام عشوائية.

# TOKEN: متغير (variable) لتخزين رمز البوت الذي تحصل عليه من BotFather في تليجرام.
TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN_HERE'  # variable (متغير): مكان لحفظ قيمة، مثل نص أو رقم.
bot = telebot.TeleBot(TOKEN)  # object (كائن): شيء يمثل البوت، مثل سيارة في العالم الحقيقي.

# list (قائمة): مجموعة من العناصر، مثل قائمة تسوق.
questions = [
    {"question": "ما هي أكبر دولة عربية من حيث المساحة؟", "options": ["A. مصر", "B. السعودية", "C. الجزائر", "D. السودان"], "answer": "C"},
    # أضف باقي الأسئلة الـ49 هنا بنفس الشكل، مثل:
    {"question": "ما هي عاصمة الإمارات العربية المتحدة؟", "options": ["A. دبي", "B. أبو ظبي", "C. الشارقة", "D. رأس الخيمة"], "answer": "B"},
    # ... (انسخ القائمة الكاملة من أعلاه، حولها إلى dictionaries - قواميس: هيكل يحتوي على مفاتيح وقيم مثل "question": "السؤال").
]

# dictionary (قاموس): هيكل بيانات يربط بين مفاتيح وقيم، مثل دفتر عناوين.
user_data = {}  # dictionary (قاموس): لتخزين حالة كل مستخدم (عدد الإجابات الصحيحة، الأسئلة الحالية).

@bot.message_handler(commands=['start'])  # decorator (زخرفة): إضافة وظيفة إلى دالة أخرى، هنا للرد على أمر /start.
def start(message):  # function (دالة): قطعة كود تُنفذ مهمة معينة، مثل تحية.
    user_id = message.chat.id  # variable (متغير): استخراج معرف المستخدم.
    user_data[user_id] = {"score": 0, "questions": random.sample(questions, 5), "current": 0}  # random.sample (عينة عشوائية): اختيار 5 أسئلة عشوائية دون تكرار.
    send_question(message)  # function call (استدعاء دالة): تشغيل دالة أخرى.

def send_question(message):  # function (دالة): إرسال السؤال الحالي.
    user_id = message.chat.id
    if user_data[user_id]["current"] < 5:  # if statement (عبارة شرطية): تحقق شرطاً، مثل إذا كان الرقم أقل من 5.
        q = user_data[user_id]["questions"][user_data[user_id]["current"]]  # indexing (فهرسة): الوصول إلى عنصر في قائمة باستخدام رقمه.
        bot.send_message(user_id, q["question"] + "\n" + "\n".join(q["options"]))  # string concatenation (ربط نصوص): جمع نصوص بـ + أو join (ربط قائمة بنصوص).
    else:
        score = user_data[user_id]["score"]  # variable (متغير): استخراج النتيجة.
        bot.send_message(user_id, f"انتهت المسابقة! نتيجتك: {score}/5")  # f-string (نص منسق): طريقة لإدراج متغيرات في نص.

@bot.message_handler(func=lambda msg: True)  # lambda (دالة مجهولة): دالة صغيرة بدون اسم.
def answer(message):  # function (دالة): التحقق من الإجابة.
    user_id = message.chat.id
    if user_id in user_data and user_data[user_id]["current"] < 5:  # in operator (عامل في): تحقق إذا كان شيء موجوداً في قائمة أو قاموس.
        q = user_data[user_id]["questions"][user_data[user_id]["current"]]
        if message.text.upper() == q["answer"]:  # upper() (تحويل إلى كبير): جعل النص كبيراً لتجنب حساسية الحروف.
            user_data[user_id]["score"] += 1  # += (إضافة وتعيين): زيادة المتغير بقيمة.
            bot.send_message(user_id, "صحيح!")
        else:
            bot.send_message(user_id, f"خطأ! الإجابة الصحيحة: {q['answer']}")
        user_data[user_id]["current"] += 1
        send_question(message)

bot.polling()  # method (طريقة): دالة داخل كائن، هنا لبدء الاستماع للرسائل.
