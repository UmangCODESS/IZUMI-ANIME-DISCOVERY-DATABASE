print("="*50)
print("\n❁´◡(`❁)🌸🤍IZUMI ANIME DISCOVERY DATABASE🤍🌸❁´◡(`❁)\n")
print("="*50)
print("\n\nWELCOME TOMODACHIIII ! 🏯")
print("\nhere you will find all the anime izumi has watched so far and how they helped her learn japanese and how can you use them in the same manner \n")
print("\nyou will get name with all its information and level of japanese it contains the vocabulary of....😭\n ")
anime= {
    "your name":{
        "title": "Your Name",
        "genre": ["romance","fantasy"],
        "rating":"8.4/10",
        "language":"Japanese",
        "country":"Japan",
        "director":"Makoto shinkai",
        "studio":"CoMix Wave Films",
        "type":"Movie",
        " release year":2016,
        "JLPT":["N3"],
        "vocabulary":["school","romantic","casual"],
        "useful for": "School vocabulary \nDaily conversations ",
        "charecters":["Taki Tachibana", "Mistuha Miyamizu"],
        "💅IZU NOTE -->" :"if you are learning because your dream is to visit japan, this movie perfectly captures the feeling of longing and connection beautifully..."

    },
    "grave of the fireflies":{
    "title":"Grave of the Fireflies",
    "genre":["historical","war","drama"],
    "rating":"8.5/10",
    "language":"japanese",
    "country":"japan",
    "director":"Isao Takahata",
    "studio":"Studio Ghibli",
    "type":"movie",
    "JLPT":["N3","N2"],
    "release year":"1988",
    "vocabulary":["family","emotional","historical"],
    "useful for":"family expressions\nemotional dialogue",
    "characters":["Seita","Setsuko"],
    "IZU NOTE--->":"Bring tissues. Seriously. 😭"
},

"violet evergarden":{
    "title":"Violet Evergarden",
    "genre":["drama","fantasy"],
    "rating":"8.9/10",
    "language":"japanese",
    "country":"japan",
    "director":"Taichi Ishidate",
    "studio":"Kyoto Animation",
    "type":"series",
    "JLPT":["N2","N1"],
    "release year":"2018",
    "vocabulary":["emotional","formal","keigo"],
    "useful for":"formal japanese\nemotional expressions",
    "characters":["Violet Evergarden","Gilbert Bougainvillea"],
    "IZU NOTE--->":"The letters in this anime are pure poetry. 💌"
},

"weathering with you":{
    "title":"Weathering With You",
    "genre":["romance","fantasy"],
    "rating":"8.3/10",
    "language":"japanese",
    "country":"japan",
    "director":"Makoto Shinkai",
    "studio":"CoMix Wave Films",
    "type":"movie",
    "JLPT":["N3"],
    "release year":"2019",
    "vocabulary":["school","romantic","daily"],
    "useful for":"daily conversations\nweather vocabulary",
    "characters":["Hodaka","Hina"],
    "IZU NOTE--->":"Rain has never looked this beautiful. 🌧️"
},

"the garden of words":{
    "title":"The Garden of Words",
    "genre":["romance","drama"],
    "rating":"7.9/10",
    "language":"japanese",
    "country":"japan",
    "director":"Makoto Shinkai",
    "studio":"CoMix Wave Films",
    "type":"movie",
    "JLPT":["N2"],
    "release year":"2013",
    "vocabulary":["formal","emotional","daily"],
    "useful for":"adult conversations\nemotional language",
    "characters":["Takao","Yukari"],
    "IZU NOTE--->":"Beautiful visuals and beautiful silence. 🍃"
},

"wolf children":{
    "title":"Wolf Children",
    "genre":["fantasy","family"],
    "rating":"8.6/10",
    "language":"japanese",
    "country":"japan",
    "director":"Mamoru Hosoda",
    "studio":"Studio Chizu",
    "type":"movie",
    "JLPT":["N3"],
    "release year":"2012",
    "vocabulary":["family","daily","friendly"],
    "useful for":"family vocabulary\ndaily speech",
    "characters":["Hana","Ame","Yuki"],
    "IZU NOTE--->":"One of the most beautiful motherhood stories ever. 🐺"
},

"the girl who leapt through time":{
    "title":"The Girl Who Leapt Through Time",
    "genre":["science fiction","romance"],
    "rating":"8.1/10",
    "language":"japanese",
    "country":"japan",
    "director":"Mamoru Hosoda",
    "studio":"Madhouse",
    "type":"movie",
    "JLPT":["N3"],
    "release year":"2006",
    "vocabulary":["school","friendly","daily"],
    "useful for":"school vocabulary\ncasual conversations",
    "characters":["Makoto","Chiaki"],
    "IZU NOTE--->":"Time travel + teenage chaos = perfection. ⏳"
},

"the boy and the beast":{
    "title":"The Boy and the Beast",
    "genre":["fantasy","adventure"],
    "rating":"7.6/10",
    "language":"japanese",
    "country":"japan",
    "director":"Mamoru Hosoda",
    "studio":"Studio Chizu",
    "type":"movie",
    "JLPT":["N3"],
    "release year":"2015",
    "vocabulary":["family","traditional","friendly"],
    "useful for":"family expressions\ntraditional vocabulary",
    "characters":["Kyuta","Kumatetsu"],
    "IZU NOTE--->":"Found family is the best family. 🐻"
},

"fruits basket":{
    "title":"Fruits Basket",
    "genre":["romance","comedy","supernatural"],
    "rating":"8.6/10",
    "language":"japanese",
    "country":"japan",
    "director":"Yoshihide Ibata",
    "studio":"TMS Entertainment",
    "type":"series",
    "JLPT":["N3"],
    "release year":"2019",
    "vocabulary":["family","friendly","emotional"],
    "useful for":"family vocabulary\ndaily conversations",
    "characters":["Tohru Honda","Yuki Soma","Kyo Soma"],
    "IZU NOTE--->":"The emotional damage is absolutely free. 😭"
},

"your lie in april":{
    "title":"Your Lie in April",
    "genre":["romance","music","drama"],
    "rating":"8.6/10",
    "language":"japanese",
    "country":"japan",
    "director":"Kyohei Ishiguro",
    "studio":"A-1 Pictures",
    "type":"series",
    "JLPT":["N3"],
    "release year":"2014",
    "vocabulary":["school","emotional","friendly"],
    "useful for":"school conversations\nemotional vocabulary",
    "characters":["Kousei","Kaori"],
    "IZU NOTE--->":"Another anime that will emotionally destroy you. 🎻"
},

"erased":{
    "title":"Erased",
    "genre":["mystery","suspense"],
    "rating":"8.4/10",
    "language":"japanese",
    "country":"japan",
    "director":"Tomohiko Ito",
    "studio":"A-1 Pictures",
    "type":"series",
    "JLPT":["N3","N2"],
    "release year":"2016",
    "vocabulary":["school","family","suspense"],
    "useful for":"daily vocabulary\ndetective language",
    "characters":["Satoru Fujinuma","Kayo Hinazuki"],
    "IZU NOTE--->":"One of the best mystery anime for beginners. 🔍"
},
"spirited away": {
    "name":" spirited away",
    "genre":["fantasy"],
    "rating":"8.6/10",
    "language":"japanese",
    "country":"Japan",
    "director":"Hayao Miyazaki",
    "studio":"studio Ghibli",
    "type":"Movie",
    "release year":"2001",
    "JLPT":["N4"],
    "vocabulary":["keigo","family words","friendly"],
    "useful for":"basic vocab\n family words\npolite japanese",
    "characters":"chihiro\nhaku",
    "💅IZU NOTE -->":"watch it while eating ramen and thank me later ✨💕 and every logic has a logic hidden in it www"

     },
"A silent voice":{
    "title":"A Silent Voice",
    "genre":["slice of life","romantic"],
    "rating":"8.9/10",
    "language":"japanese",
    "country":"japan",
    "director":"Naoko Yamada",
    "studio":"Kyoto Animation",
    "type":"movie",
    "JLPT":["N3"],
    "vocabulary":["bullying","emotional","sign language"],
    "release year":"2016",
    "useful for":"emotional expression\nfriendship vocab",
    "characters":"Soya\nShoko",
    "IZU NOTE--->":"bullying isn't cool 🤌 and your kindness can change the way people perceive the world"

     },
"barakamon":{
            "title": "Barakamon",
        "genre": ["slice of life"],
        "rating":"8.8/10",
        "language":"Japanese",
        "country":"Japan",
        "director":"Masaki Tachibana",
        "studio":"kinema citrus",
        "type":"series\n 12 episodes",
        " release year":2000,
        "JLPT":["N4"],
        "vocabulary":["village expressions","daily"],
        "useful for": "village life\n casual speech\nDaily conversations ",
        "Charecters":["seishuu","naru"],
        "💅IZU NOTE -->" :"idk haven't watched  yet ..."


     },
"mushishi":{
        "title": "Mushishi",
        "genre": ["fantasy","nature"],
        "rating":"9.0/10",
        "language":"Japanese",
        "country":"Japan",
        "director":"Hiroshi Nagahama",
        "studio":"Artland",
        "type":"series\n26 episodes",
        " release year":2016,
        "JLPT":["N3"],
        "vocabulary":["nature","traditional","simple words"],
        "useful for": "nature vocabs\ntraditional and calm speech  ",
        "charecters":["Ginko"],
        "💅IZU NOTE -->" :"..."

},
"nastume's book of friends":{
        "title": "Natsume's book of friends",
        "genre": ["supernatural"],
        "rating":"8.9/10",
        "language":"Japanese",
        "country":"Japan",
        "director":"Takahiro Omari",
        "studio":"Brain's base",
        "type":"multiple seasons",
        " release year":2016,
        "JLPT":["N3"],
        "vocabulary":["family","keigo","simple words","daily"],
        "useful for": "Family vocabs\n respectful jap\nDaily conversations ",
        "charecters":["Natsume", "Modara"],
        "💅IZU NOTE -->" :"y..."


     },
"gakuen babysitter":{
    "title":"Gakuen Babysitter",
    "genre":["slice of life","comedy"],
    "rating":"7.8/10",
    "language":"japanese",
    "country":"japan",
    "director":"Shusei Morishita",
    "studio":"Brain's Base",
    "type":"movie",
    "JLPT":["N4","N3"],
    "release year":"2018",
    "vocabulary":["kid vocabs","friendly","family","school"],
    "useful for":"children's expression\nfriendship vocab\nfamily vocabulary\n school life",
    "characters":["Ryuichi Kashima","Kotaro","Hayato Kamitani"],
    "IZU NOTE--->":"A heartwarming anime with slow, clear converstions . Excellet for beginner moving toward intermediate japanese"
 },
 "oregairu":{
     "title":"Oregairu ",
    "genre":["romance","comedy","school"],
    "rating":"8.0/10",
    "language":"japanese",
    "country":"japan",
    "director":["Ai Yoshimura(Season1)","Kei Oikawa(Season 2-3)"],
    "studio":["Brain's base(S1)","Feel(S2&S3)"],
    "type":"tv series,38(Across 3 seasons)",
    "JLPT":["N2","N1"],
    "release year":"2013",
    "vocabulary":["school","emotional","sarcarm","comedy","formal"],
    "useful for":"emotional expression\nsarcarm,formal/informal speech\nschool vocabulary",
    "characters":["Hachiman Hikigaya","Yukino Yukinoshita","Yui Yuigahama"],
    "IZU NOTE--->":"Excellent for advanced learner because the dialogue is subtle and full of implied meanings"
 },
 "death note":{
     "title":"Death note",
    "genre":["mysterious","suspense","intellectual"],
    "rating":"8.9/10",
    "language":"japanese",
    "country":"japan",
    "director":"Naoko Yamada",
    "studio":"Kyoto Animation",
    "type":"movie",
    "JLPT":["N3"],
    "release year":"2016",
    "vocabulary":["emotional","friendly","suspense"],
    "useful for":"emotional expression\nfriendship vocab",
    "characters":["Light Yagami","L","Ryuk","Misa Amane"],
    "IZU NOTE--->":"Great for listening practice if you are interested in analytical language and formal language"
 },
 "i want to eat your pancreas":{
     "title":"kimi no suizo o tabetai",
    "genre":["slice of life","romance"],
    "rating":"8.5/10",
    "language":"japanese",
    "country":"japan",
    "director":"Shinchiroo Ushijima",
    "studio":"Studio VOLN",
    "type":"movie",
    "JLPT":["N3","N2"],
    "release year":"2018",
    "vocabulary":["emotional","friendly","school"],
    "useful for":"emotional expression\nfriendship vocab",
    "characters":["Sakura Yamauchi","Haruki Shiga"],
    "IZU NOTE--->": "A Beautiful movie with emotional but relatively natural dialogue , making it useful for improving listening comprehension "
 }
}
def pri(details):
    for key,value in details.items():
     print(f"\n{key}:{value}\n") 
def sorry():
    print("Sorry😭😭")
    print("Izumi haven't watched this anime yet...")
    time.sleep(1)
    print("gomennasaiiiyooo 🙇🏻🙇🏻\n\n")

import time
def loading():
     print("chotto matte 🎏🎏")

     print("="*50)
     print("🔍Searching....")
     for i in range(3,0,-1):   #used range to count slowlyy
      print(i)
     time.sleep(2)
def anime_by_name():
       if name in anime:
         details = anime[name]     
         print("anime found ! ✅")
         print("="*50)
         pri(details)
       else:
          sorry()
found= False      # this is useful for the for loop when you are trying to write a something afer couldn't find the anime just write 
                    # if found== False next line print()
import random
while True:

 
 print("\n============================❁´◡`❁🌼🌻MENU🌻🌼❁´◡`❁==================================\n")
 print("\n1.SEARCH BY NAME🐼🧸💞\n2.SEARCH BY GENRE🩷🦄\n3.SEARCH BY JLPT LEVEL💖📚\n4.IZUMI RECOMMANDATION💕💌\n5. VOCABULARY 📝🎼\n6.SURPRISE MEEE 🎊🎁\n7..EXIT💌\n")

 choice = int(input("enter your choice🐼💕  :"))
   
 if(choice==1):
       name= input("enter the anime name: ").strip().lower()
       loading()
       anime_by_name()

 elif(choice==2):
       genre = input("Enter Genre 🐼🌻💖 : ").strip().lower()
       loading()
       found= False
       for anime_name, details in anime.items():
           if genre in details["genre"]:
               print("ANIME FOUND 💖🥳\n")
               found = True
               print("="*50)
               pri(details)   
       if found == False:
           print("izumii haven't watched this genre yett 🥹🥹")
   
 elif(choice==3):
       JLPT_level = input("Enter the JLPT level 📚🌻 : ").strip().upper()
       loading()
       found = False 
       for anime_name, details in anime.items():
           if JLPT_level in details["JLPT"]:
               print(f"JLPT LEVEL {JLPT_level} ANIME 🧸📚💌")
               found = True
               print("="*50)
               pri(details)
       if found == False:
           print("izummi haven't watched any anime OF THIS LEVEL 🥹💕🌻")


 elif(choice==4):
       print("\n\n ==================THE HIDDEN IZUMII GEMS💎 =====================")
       print("wait 3 seconds....😉💕\n\n")
       time.sleep(3)
       FAV= ["-->TENKI NO KO 🌻⛈️🌈🌧️",
             "-->I WANT TO EAT YOUR PANCREAS💕🌻🥹",
             "-->YOUR NAMEE'💎🧸💌 ",
             "-->OREGAIRU📚🏫",
             "-->VIOLET EVERGARDEN🥹💖💌",
             "----->>LIST IS UNDER CONSTRUCTION....🧸🌻"]
       for anime in FAV:                                     # important feature must remember for the next project by it you can start 
           print(anime)    
                                             # every line of a list from new line🧸
 elif(choice==5):
     print("what type of vocabs are searching for....🥹💖")
     print("1.school vocabs📚✨\n 2.romantic expression 💖🫧\n 3.Comedy 😜 \n 4.Emotional 🥹🌻\n 5.Family👑 \n 6.Friendly💌✨\n 7.Keigo\ honorofic expression🧧 ")
     selected = int(input("Enter your choice 🧸 : "))

     if(selected== 1):
         vocabulary= "school"
     
     elif(selected==2):
         vocabulary= "romantic"
     elif(selected==3):
         vocabulary= "comedy"
     elif(selected==4):
         vocabulary= "emotional"
     elif(selected==5):
         vocabulary= "family"
     elif(selected==6):
         vocabulary= "friendly"
     elif(selected==7):
         vocabulary= "keigo"
         
     else:
         print("errorrr yarrr 🐈‍⬛")
         vocabulary= None
     if vocabulary:
         found= False

         for anime_name, details in anime.items():
                if vocabulary in details["vocabulary"]:
                    print(f"🌼{anime_name}")
                    pri(details)
                    found= True
     if found ==False:
         print("no anime found 🥹")
 
 elif(choice==6):
     import random
     anime_name = random.choice(list(anime.keys()))
     details = anime[anime_name]
     loading()
     print("🧸✨ IZUMI CHOSE THIS ANIME FOR YOUU 🧸✨")
     pri(details)
 elif(choice==7):
       print("SAYING BYE👋🏻🥹")
       time.sleep(1)
       print("\nTHANK YOUU FOR COMING HERE IN IZUMII'S CORNER 🧸💕 IF YOU FOUND IT KAWAII MATA KITE NEEEE ~~ MATA NE 💖\n\n")
       break
 else:
     print("INVALID CHOICE 🥹MACHIGAYETAKAMO NEE ~~~")
  
        

