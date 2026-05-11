import telebot
import time

# حط المعلومات ديالك هنا
TOKEN ='*******97359:A****I82************Q'
CHAT_ID= 6**********3

bot = telebot.TeleBot(TOKEN)

def check_and_send():
    # قيم تجريبية (هنا فين غتربطها مع السنسور مستقبلاً)
    fridge_temp = 6  # مثال لثلاجة
    freezer_temp = -15 # مثال لمجمد
    
    report = "📋 **تقرير سلامة الغذاء (بلدية رأس الخيمة)**\n"
    report += "------------------------------\n"
    
    # فحص الثلاجة
    if fridge_temp > 5:
        report += f"⚠️ الثلاجة: {fridge_temp}°C (خطر ❌)\n"
    else:
        report += f"✅ الثلاجة: {fridge_temp}°C (آمن)\n"
        
    # فحص المجمد
    if freezer_temp > -18:
        report += f"⚠️ المجمد: {freezer_temp}°C (خطر ❌)\n"
    else:
        report += f"✅ المجمد: {freezer_temp}°C (آمن)\n"
    
    bot.send_message(CHAT_ID, report, parse_mode='Markdown')

if __name__ == "__main__":
    print("البوت بدأ العمل.. سيتم إرسال تقرير كل 10 دقائق.")
    while True:
        try:
            check_and_send()
            # 600 ثانية تساوي 10 دقائق
            time.sleep(600) 
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(10) # كيتسنى شوية ويعاود يحاول إلا طاح الريزو



