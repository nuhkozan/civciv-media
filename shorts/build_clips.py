import subprocess
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
import os
U=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","videos")+"/"
SRC={"b2":U+"bolum-02-hayvanlar.mp4","b3":U+"bolum-03-oyuncaklar.mp4","b5":U+"bolum-05-yiyecekler.mp4","b1":U+"bolum-01-merhaba.mp4"}
def overlay(head,sub,out):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    def pill(txt,y,size,fill,fg):
        f=ImageFont.truetype(F,size)
        while d.textlength(txt,font=f)>940: size-=2; f=ImageFont.truetype(F,size)
        w=d.textlength(txt,font=f)
        d.rounded_rectangle([540-w/2-40,y,540+w/2+40,y+size+60],radius=50,fill=fill)
        d.text((540,y+(size+60)/2),txt,font=f,fill=fg,anchor="mm")
    pill(head,230,80,(255,140,30,255),(255,255,255,255))
    pill(sub,1330,52,(255,253,245,255),(70,38,15,255))
    pill("Google Play'de ara: Civciv İngilizce",1560,44,(70,38,15,255),(255,230,120,255))
    im.save(out)
def clip(src,start,dur,head,sub,out):
    overlay(head,sub,"ov_tmp.png")
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(start),"-t",str(dur),"-i",SRC[src],"-i","ov_tmp.png","-filter_complex",
     "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:5[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2[v];[v][1:v]overlay=0:0,format=yuv420p[o]",
     "-map","[o]","-map","0:a?","-c:v","libx264","-preset","veryfast","-crf","23","-c:a","aac","-b:a","128k","-movflags","+faststart",out],check=True)
SUB="Çocuğunuzla birlikte söyleyin!"
CLIPS=[("b2",4,"Duck = Ördek","k01_duck.mp4"),("b3",4,"Ball = Top","k02_ball.mp4"),("b5",4,"Apple = Elma","k03_apple.mp4"),
("b2",27.5,"Cat = Kedi","k04_cat.mp4"),("b3",28,"Teddy Bear = Oyuncak ayı","k05_teddy.mp4"),("b5",28.5,"Banana = Muz","k06_banana.mp4"),("b2",52.5,"Dog = Köpek","k07_dog.mp4"),
("b3",53,"Kite = Uçurtma","k08_kite.mp4"),("b5",53.5,"Bread = Ekmek","k09_bread.mp4"),("b2",77.5,"Cow = İnek","k10_cow.mp4"),
("b3",78,"Balloon = Balon","k11_balloon.mp4"),("b5",78.5,"Milk = Süt","k12_milk.mp4"),("b2",103,"Elephant = Fil","k13_elephant.mp4"),("b3",103,"Blocks = Bloklar","k14_blocks.mp4"),
("b2",129.5,"Lion = Aslan","k15_lion.mp4"),("b3",129.5,"Puzzle = Yapboz","k16_puzzle.mp4"),("b5",103.5,"Egg = Yumurta","k17_egg.mp4"),("b2",155,"Fish = Balık","k18_fish.mp4"),("b3",155,"Drum = Davul","k19_drum.mp4"),("b5",129.5,"Cheese = Peynir","k20_cheese.mp4"),("b2",180.5,"Bird = Kuş","k21_bird.mp4"),
("b2",205.5,"Frog = Kurbağa","k22_frog.mp4"),("b2",230.5,"Bear = Ayı","k23_bear.mp4"),("b3",180.5,"Robot = Robot","k24_robot.mp4"),("b3",205.5,"Yo-yo = Yo-yo","k25_yoyo.mp4"),("b3",230.5,"Doll = Bebek","k26_doll.mp4"),("b5",180.5,"Ice Cream = Dondurma","k27_icecream.mp4"),("b5",205.5,"Orange = Portakal","k28_orange.mp4"),
("b5",155,"Cake = Pasta","k29_cake.mp4"),("b5",230.5,"Watermelon = Karpuz","k30_watermelon.mp4"),("b1",9,"Hello = Merhaba","k31_hello.mp4"),("b1",46,"Hi = Selam","k32_hi.mp4"),("b1",76,"Goodbye = Hoşça kal","k33_goodbye.mp4"),("b1",101,"Please = Lütfen","k34_please.mp4"),("b1",127,"Thank you = Teşekkürler","k35_thankyou.mp4")]
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    for s,t,h,o in CLIPS:
        if not os.path.exists(os.path.join(here,o)): clip(s,t,18,h,SUB,os.path.join(here,o))
    if os.path.exists("ov_tmp.png"): os.remove("ov_tmp.png")
