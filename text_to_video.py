import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler,filters

import time
import replicate

from PIL import Image
import requests as req
from deep_translator import GoogleTranslator

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logging.getLogger("httpx").setLevel(logging.WARNING)

 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):




    await update.message.reply_text("سلام، به ربات ساخت ویدئوی آیولرن خوش آمدید، کافیست متن مورد نظر خود را به فارسی برایم ارسال کنید تا ویدئوی ساخته شده را برای شما بفرستم😍")
    # await context.bot.send_photo(chat_id=update.effective_chat.id,photo=open('1.jpg','rb'),caption='✅تصویر مورد نظر شما ارسال شد')

    # await context.bot.send_voice(chat_id=update.effective_chat.id,voice=open('voice1.ogg','rb'),caption='ویس تقدیم شما')


    # await context.bot.send_message(chat_id=update.effective_chat.id, text="سلام چطوری؟")



async def make_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text= update.message.text

    msg= await update.message.reply_text("متن شما با موفقیت دریافت شد.")


    print(text)

    
    en = GoogleTranslator(source="auto", target="en").translate(text)
    prompt=en

    await msg.edit_text("متن شما پردازش شده است، در حال ساخت ویدئو...⌛ \n\n این فرآیند ممکن است چند دقیقه طول بکشد.")

    output = replicate.run(
        "cjwbw/videocrafter:02edcff3e9d2d11dcc27e530773d988df25462b1ee93ed0257b6f246de4797c8",
        input={
            "prompt": prompt,
            "save_fps": 10,
            "ddim_steps": 50,
            "unconditional_guidance_scale": 12
        }
    )
    
    

    await msg.edit_text("ویدئو شما ساخته شده است، در حال ارسال...")

    print(output)
    # img=Image.open(req.get(output[0],stream=True).raw)
    # img

    videourl=output

    await msg.delete()


    await update.message.reply_video(video=videourl)









application = ApplicationBuilder().token('کد ای پی آی ربات تلگرام خود را وارد کنید').build()
start_handler = CommandHandler('start' , start)
application.add_handler(start_handler)
# start_handler = CommandHandler('test' , test)
# application.add_handler(start_handler)

new_h= MessageHandler( filters.TEXT , make_image)
application.add_handler(new_h)




application.run_polling()


